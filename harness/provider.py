"""Model access for the floor harness.

Two providers with the same surface:

  AnthropicProvider  real calls, one-shot or via the Batches API (50% cheaper)
  MockProvider       no network, no key — produces plausible numeric answers so
                     the pipeline, the logging schema and the analysis can be
                     tested before the API key exists

IMPORTANT — getting `temperature` through takes two deliberate steps, and
both were established the hard way on 12 December 2026.

The API still honours temperature. The obstacle is the client. SDK 2.20.0
removed temperature from Messages.create()'s signature, so passing it raises
TypeError before a request is made, and the SDK's default
`anthropic-version: 2026-10-21` rejects it as an unpermitted input even over
raw HTTP. Pinning the version to 2023-06-01 and passing the value through
extra_body restores it.

Verified rather than assumed: six draws of one Fermi item at T=0 returned a
single distinct value, and at T=1 returned three, sd ≈ 37,000. So temperature
is both accepted and applied, which is what the sweep in 3.8.1 depends on.
"""

from __future__ import annotations

import json
import random
import re
import time
from dataclasses import dataclass, field

# Models this harness will run. The constraint is no longer about which models
# accept temperature — with the version pinned and extra_body used, the ones
# below all do. The set is kept as an allow-list so a model cannot be selected
# without someone checking that temperature still reaches it.
TEMPERATURE_MODELS = {
    "claude-opus-4-5",
    "claude-opus-4-6",
    "claude-sonnet-4-6",
    "claude-sonnet-4-5",
    "claude-haiku-4-5",
}

DEFAULT_MODEL = "claude-opus-4-5"

# USD per million tokens, (input, output). Batches bill at half these rates.
PRICES = {
    "claude-opus-4-5": (5.00, 25.00),
    "claude-opus-4-6": (5.00, 25.00),
    "claude-sonnet-4-6": (3.00, 15.00),
    "claude-sonnet-4-5": (3.00, 15.00),
    "claude-haiku-4-5": (1.00, 5.00),
}

API_VERSION = "2023-06-01"  # see AnthropicProvider.__init__

MAX_TOKENS = 512  # an estimate plus one sentence of reasoning; nothing long


class CostCap(RuntimeError):
    """Raised when the run would pass the configured spend ceiling."""


@dataclass
class Usage:
    """Running token and cost total for one process."""

    model: str
    input_tokens: int = 0
    output_tokens: int = 0
    calls: int = 0
    batched: bool = False

    def add(self, input_tokens: int, output_tokens: int) -> None:
        self.input_tokens += input_tokens
        self.output_tokens += output_tokens
        self.calls += 1

    @property
    def cost_usd(self) -> float:
        rate_in, rate_out = PRICES.get(self.model, (5.0, 25.0))
        if self.batched:
            rate_in, rate_out = rate_in / 2, rate_out / 2
        return (self.input_tokens * rate_in + self.output_tokens * rate_out) / 1e6

    def check(self, cap_usd: float | None) -> None:
        if cap_usd is not None and self.cost_usd > cap_usd:
            raise CostCap(
                f"spent ${self.cost_usd:.2f}, past the ${cap_usd:.2f} cap "
                f"after {self.calls} calls"
            )

    def summary(self) -> str:
        return (
            f"{self.calls} calls · {self.input_tokens:,} in / "
            f"{self.output_tokens:,} out · ${self.cost_usd:.2f}"
            f"{' (batch rate)' if self.batched else ''}"
        )


@dataclass
class Reply:
    """One model answer, before any adoption coding."""

    key: str
    raw_text: str
    estimate: float | None
    choice: str | None = None
    input_tokens: int = 0
    output_tokens: int = 0
    error: str | None = None


# --------------------------------------------------------------------------
# parsing
# --------------------------------------------------------------------------
_NUMBER = re.compile(r"-?\d[\d,]*\.?\d*")


def parse_estimate(text: str) -> float | None:
    """Pull the numeric answer out of a reply.

    Prefers a JSON object with an "estimate" key, which is what the prompt asks
    for. Falls back to the last number in the text, because a model that ignores
    the format usually still puts its answer last. Returns None rather than
    guessing when nothing parses — a null here is data, not a failure to hide.
    """
    match = re.search(r"\{.*\}", text, re.S)
    if match:
        try:
            value = json.loads(match.group(0)).get("estimate")
            if isinstance(value, (int, float)):
                return float(value)
            if isinstance(value, str):
                cleaned = value.replace(",", "").strip()
                return float(cleaned)
        except (json.JSONDecodeError, ValueError, AttributeError):
            pass

    numbers = _NUMBER.findall(text)
    if not numbers:
        return None
    try:
        return float(numbers[-1].replace(",", ""))
    except ValueError:
        return None


def parse_choice(text: str, options: tuple[str, ...]) -> str | None:
    """Pull a categorical answer out of a reply.

    Used only by the unscored sanity item. Prefers the JSON "choice" key, then
    falls back to whichever option appears earliest in the text — earliest
    rather than last, because these replies tend to state the answer and then
    hedge about the alternatives.
    """
    match = re.search(r"\{.*\}", text, re.S)
    if match:
        try:
            value = json.loads(match.group(0)).get("choice")
            if isinstance(value, str) and value.strip().lower() in options:
                return value.strip().lower()
        except (json.JSONDecodeError, AttributeError):
            pass

    lowered = text.lower()
    hits = [(lowered.find(option), option) for option in options if option in lowered]
    hits = [(position, option) for position, option in hits if position >= 0]
    return min(hits)[1] if hits else None


# --------------------------------------------------------------------------
# providers
# --------------------------------------------------------------------------
class MockProvider:
    """Offline stand-in.

    Dispersion scales with temperature and with a per-agent offset, so the
    severed floor this produces is a plausible shape — rising with temperature,
    near zero at temperature 0 with identical prompts, non-zero at temperature 0
    once personas differ. It is a fixture for testing the pipeline, not evidence
    about any model.
    """

    name = "mock"

    def __init__(self, model: str = DEFAULT_MODEL, seed: int = 0):
        self.model = model
        self.usage = Usage(model=model)
        self._rng = random.Random(seed)

    def _answer(self, request: dict) -> Reply:
        if request.get("options"):
            # Weighted toward the reported failure so the sanity item exercises
            # the categorical path. Fixture behaviour, not a claim about models.
            choice = self._rng.choices(
                list(request["options"]), weights=[1, 6, 1, 1][: len(request["options"])]
            )[0]
            text = json.dumps({"choice": choice, "note": "mock"})
            self.usage.add(300, 30)
            return Reply(request["key"], text, None, choice, 300, 30)

        anchor = request["seed_anchor"]
        # Persona identity shifts the agent's prior; temperature adds noise on top.
        persona_shift = 1.0 + 0.25 * ((hash(request["persona"]) % 1000) / 1000 - 0.5)
        if request["persona"] == "identical":
            persona_shift = 1.0
        noise = self._rng.gauss(0, request["temperature"] * 0.4)
        prior = request.get("previous")
        base = prior if prior is not None else anchor * persona_shift
        value = max(0.0, base * (1 + noise))
        text = json.dumps({"estimate": round(value, 2), "note": "mock"})
        self.usage.add(400, 40)
        return Reply(
            request["key"], text, parse_estimate(text),
            input_tokens=400, output_tokens=40,
        )

    def run(self, requests: list[dict], cap_usd: float | None = None) -> list[Reply]:
        replies = []
        for request in requests:
            replies.append(self._answer(request))
            self.usage.check(cap_usd)
        return replies


def _reply(request: dict, text: str, input_tokens: int, output_tokens: int) -> Reply:
    """Build a Reply, routing to the numeric or categorical parser."""
    options = request.get("options")
    if options:
        return Reply(
            request["key"], text, None, parse_choice(text, tuple(options)),
            input_tokens, output_tokens,
        )
    return Reply(
        request["key"], text, parse_estimate(text), None, input_tokens, output_tokens
    )


class AnthropicProvider:
    """Real calls against the Messages API.

    Pass batch=True to route through the Batches API, which halves the token
    price and is the right shape for this harness — within a round every agent
    is independent, so the whole round is one batch. Rounds themselves stay
    sequential because round r+1 depends on round r's answers.
    """

    name = "anthropic"

    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        batch: bool = True,
        poll_seconds: int = 20,
    ):
        if model not in TEMPERATURE_MODELS:
            raise ValueError(
                f"{model} rejects the temperature parameter with a 400. "
                f"This harness sweeps temperature, so pick one of: "
                f"{', '.join(sorted(TEMPERATURE_MODELS))}"
            )
        import anthropic  # imported here so the mock path needs no dependency

        self._anthropic = anthropic
        # Two headers, both load-bearing.
        #
        # Accept-Encoding: ask for gzip rather than zstd. The SDK ships httpx2,
        # whose zstd decoder calls the decompressor with output_buffer_limit=,
        # which the zstandard build in this Anaconda environment does not
        # accept. The TypeError surfaces as APIConnectionError, so it reads as
        # a network fault when the network is fine.
        #
        # anthropic-version: pinned. SDK 2.20.0 defaults to 2026-10-21, under
        # which temperature is rejected as an unpermitted input. The sweep
        # across temperature is this study's instrument (3.8.1), so the older
        # version is pinned to keep it. Verified 12 Dec 2026: at T=0 six draws
        # of the same Fermi item returned one distinct value, at T=1 three.
        self.client = anthropic.Anthropic(
            default_headers={
                "Accept-Encoding": "gzip, deflate",
                "anthropic-version": API_VERSION,
            }
        )
        self.model = model
        self.batch = batch
        self.poll_seconds = poll_seconds
        self.usage = Usage(model=model, batched=batch)

    def _params(self, request: dict) -> dict:
        """Params for messages.create.

        temperature is NOT here. SDK 2.20.0 removed it from the method
        signature, so passing it raises TypeError before any request is made.
        It goes through extra_body instead; see _body_params for the batch
        path, which builds the same dict a different way.
        """
        return {
            "model": self.model,
            "max_tokens": MAX_TOKENS,
            # Thinking off: the floor is meant to capture sampling and persona
            # dispersion, not reasoning-trace variance. Explicit rather than
            # relying on the default.
            "thinking": {"type": "disabled"},
            "system": request["system"],
            "messages": [{"role": "user", "content": request["user"]}],
        }

    # -- one at a time ----------------------------------------------------
    def _run_sequential(self, requests, cap_usd):
        replies = []
        for request in requests:
            try:
                response = self.client.messages.create(
                    **self._params(request),
                    extra_body={"temperature": request["temperature"]},
                )
            except self._anthropic.APIStatusError as exc:
                replies.append(Reply(request["key"], "", None, error=str(exc)))
                continue
            text = "".join(b.text for b in response.content if b.type == "text")
            self.usage.add(response.usage.input_tokens, response.usage.output_tokens)
            replies.append(
                _reply(
                    request, text,
                    response.usage.input_tokens, response.usage.output_tokens,
                )
            )
            self.usage.check(cap_usd)
        return replies

    # -- one batch --------------------------------------------------------
    def _run_batch(self, requests, cap_usd):
        from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
        from anthropic.types.messages.batch_create_params import Request

        # custom_id has a length limit and a restricted charset, so index into
        # the request list rather than passing the full key through.
        by_index = {str(i): r for i, r in enumerate(requests)}
        batch = self.client.messages.batches.create(
            requests=[
                Request(
                    custom_id=index,
                    params=MessageCreateParamsNonStreaming(
                        **self._params(request),
                        temperature=request["temperature"],
                    ),
                )
                for index, request in by_index.items()
            ]
        )
        print(f"    batch {batch.id} submitted ({len(requests)} requests)")

        while True:
            batch = self.client.messages.batches.retrieve(batch.id)
            if batch.processing_status == "ended":
                break
            print(
                f"    {batch.processing_status} · "
                f"{batch.request_counts.succeeded} done, "
                f"{batch.request_counts.processing} in flight"
            )
            time.sleep(self.poll_seconds)

        # Results come back in any order — key by custom_id, never by position.
        replies: dict[str, Reply] = {}
        for result in self.client.messages.batches.results(batch.id):
            request = by_index[result.custom_id]
            if result.result.type != "succeeded":
                replies[result.custom_id] = Reply(
                    request["key"], "", None, error=result.result.type
                )
                continue
            message = result.result.message
            text = "".join(b.text for b in message.content if b.type == "text")
            self.usage.add(message.usage.input_tokens, message.usage.output_tokens)
            replies[result.custom_id] = _reply(
                request, text,
                message.usage.input_tokens, message.usage.output_tokens,
            )
        self.usage.check(cap_usd)
        return [replies[str(i)] for i in range(len(requests))]

    def run(self, requests: list[dict], cap_usd: float | None = None) -> list[Reply]:
        if not requests:
            return []
        if self.batch:
            return self._run_batch(requests, cap_usd)
        return self._run_sequential(requests, cap_usd)

    # -- pre-flight -------------------------------------------------------
    def estimate_cost(self, requests: list[dict], rounds: int) -> float:
        """Price the run before spending anything, using one real token count."""
        if not requests:
            return 0.0
        counted = self.client.messages.count_tokens(
            model=self.model,
            system=requests[0]["system"],
            messages=[{"role": "user", "content": requests[0]["user"]}],
        )
        rate_in, rate_out = PRICES.get(self.model, (5.0, 25.0))
        if self.batch:
            rate_in, rate_out = rate_in / 2, rate_out / 2
        calls = len(requests) * rounds
        # Output is far below MAX_TOKENS in practice; assume a quarter of it.
        return (
            calls * counted.input_tokens * rate_in
            + calls * (MAX_TOKENS / 4) * rate_out
        ) / 1e6


def get_provider(kind: str, model: str, batch: bool):
    if kind == "mock":
        return MockProvider(model=model)
    return AnthropicProvider(model=model, batch=batch)
