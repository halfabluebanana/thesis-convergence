"""Turn the Moltbook archive into a sender-receiver event stream.

The time-series lab cached seven comment columns, which was all that lab needed.
A relational event model needs to know who each message was aimed at, so we pull
two more: the comment's own id, and the id of whatever it replies to.

Receiver is resolved in two steps:

  parent_id matches another comment  ->  receiver is that comment's author
  parent_id is missing or unmatched  ->  receiver is the post's author

Prints fill rates for both, because the second case is a weaker claim about who
was being addressed and we need to know how much of the stream rests on it.

Writes data/moltbook_events.parquet. Does not touch the lab's cache.
"""

from pathlib import Path

import pandas as pd
import requests

DATASET = "AIcell/moltbook-data"
DATA = Path(__file__).resolve().parent.parent / "data"

POST_COLS = ["id", "created_at", "submolt_name", "author_id"]
COMMENT_COLS = [
    "id", "post_id", "parent_id", "created_at", "depth",
    "author_id", "upvotes", "author_karma", "author_follower_count",
]


def parquet_urls():
    url = (
        "https://datasets-server.huggingface.co/parquet"
        f"?dataset={DATASET.replace('/', '%2F')}"
    )
    files = requests.get(url, timeout=120).json()["parquet_files"]
    out = {}
    for f in files:
        out.setdefault(f["config"], []).append(f["url"])
    return out


def main():
    DATA.mkdir(exist_ok=True)
    urls = parquet_urls()
    print(f"shards: " + ", ".join(f"{k}={len(v)}" for k, v in urls.items()), flush=True)

    posts = pd.concat(
        [pd.read_parquet(u, columns=POST_COLS) for u in urls["posts"]],
        ignore_index=True,
    )
    print(f"posts    {len(posts):>9,}", flush=True)

    comments = pd.concat(
        [pd.read_parquet(u, columns=COMMENT_COLS) for u in urls["comments"]],
        ignore_index=True,
    )
    print(f"comments {len(comments):>9,}", flush=True)

    for df in (posts, comments):
        df["created_at"] = pd.to_datetime(df["created_at"], format="mixed", utc=True)

    # How much of the stream carries an explicit parent at all.
    has_parent = comments["parent_id"].notna()
    print(f"\nparent_id present      {has_parent.mean():.4f} "
          f"({has_parent.sum():,} rows)", flush=True)

    # Step one: parent is another comment.
    author_of_comment = comments.set_index("id")["author_id"]
    comments["receiver"] = comments["parent_id"].map(author_of_comment)
    matched = comments["receiver"].notna()
    print(f"parent matched comment {matched.mean():.4f} "
          f"({matched.sum():,} rows)", flush=True)

    # Step two: everything else is addressed to the post's author.
    author_of_post = posts.set_index("id")["author_id"]
    fallback = comments["post_id"].map(author_of_post)
    comments["receiver_source"] = matched.map(
        {True: "parent_comment", False: "post_author"}
    )
    comments["receiver"] = comments["receiver"].fillna(fallback)

    resolved = comments["receiver"].notna()
    print(f"receiver resolved      {resolved.mean():.4f} "
          f"({resolved.sum():,} rows)", flush=True)

    events = comments[resolved].copy()
    events = events.rename(columns={"author_id": "sender", "created_at": "t"})
    # An agent replying to itself is not a transmission event.
    self_loop = events["sender"] == events["receiver"]
    print(f"self-replies dropped   {self_loop.mean():.4f} "
          f"({self_loop.sum():,} rows)", flush=True)
    events = events[~self_loop]

    events = events.sort_values("t").reset_index(drop=True)
    events["event_id"] = range(len(events))

    # Carry the community label down so a submolt can be analysed on its own.
    events = events.merge(
        posts[["id", "submolt_name"]].rename(columns={"id": "post_id"}),
        on="post_id", how="left",
    )

    keep = [
        "event_id", "t", "sender", "receiver", "post_id", "depth",
        "receiver_source", "submolt_name", "upvotes",
        "author_karma", "author_follower_count",
    ]
    events = events[keep]

    out = DATA / "moltbook_events.parquet"
    events.to_parquet(out, index=False)

    print(f"\nevents   {len(events):>9,}")
    print(f"senders  {events.sender.nunique():>9,}")
    print(f"receivers{events.receiver.nunique():>9,}")
    print(f"window   {events.t.min()} -> {events.t.max()}")
    print(f"\nreceiver provenance:\n{events.receiver_source.value_counts(normalize=True).to_string()}")
    print(f"\ntop submolts by events:\n{events.submolt_name.value_counts().head(10).to_string()}")
    print(f"\nwrote {out}  ({out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
