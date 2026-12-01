"""How deep do Moltbook threads actually go, in the 78-day archive?

Our own 12-day snapshot was 93.6% top-level comments, with only ~1,900 comments
at depth 2 or more. A relational event model needs sustained back-and-forth, so
that snapshot cannot support one. The question here is whether the longer archive
has the same shape -- in which case more data does not help -- or enough absolute
volume at depth 2+ to model even at the same proportion.

The archive ships parent_id but no depth column, so depth is derived by walking
each comment up its parent chain. A comment whose parent is not another comment
in the archive sits at depth 0: it hangs off a post.

The archive polls incrementally, so the same comment appears in several daily
dumps. We deduplicate on comment id before counting anything.

Only three columns are read, which keeps the download well under the 959 MB the
comments subset occupies with its text.

Writes data/observatory_depth.csv.
"""

from pathlib import Path

import pandas as pd
import requests

DATASET = "SimulaMet/moltbook-observatory-archive"
DATA = Path(__file__).resolve().parent.parent / "data"
COLS = ["id", "post_id", "parent_id", "created_at"]
MAX_DEPTH = 40  # guard against a cycle in the parent chain


def shard_urls():
    url = (
        "https://datasets-server.huggingface.co/parquet"
        f"?dataset={DATASET.replace('/', '%2F')}"
    )
    files = requests.get(url, timeout=120).json()["parquet_files"]
    return [f["url"] for f in files if f["config"] == "comments"]


def load(urls):
    frames = []
    for i, u in enumerate(urls, 1):
        frames.append(pd.read_parquet(u, columns=COLS))
        if i % 25 == 0 or i == len(urls):
            print(f"  {i}/{len(urls)} shards", flush=True)
    df = pd.concat(frames, ignore_index=True)
    print(f"rows before dedupe {len(df):>10,}", flush=True)
    df = df.drop_duplicates(subset="id")
    print(f"unique comments    {len(df):>10,}", flush=True)
    return df


def depths(df):
    """Walk each comment up its parent chain, counting comment-to-comment hops."""
    parent = dict(zip(df["id"], df["parent_id"]))
    comment_ids = set(df["id"])

    cache = {}

    def depth_of(cid):
        chain = []
        cur = cid
        while True:
            if cur in cache:
                base = cache[cur]
                break
            p = parent.get(cur)
            if p is None or p not in comment_ids:
                base = 0          # hangs off a post
                break
            if len(chain) > MAX_DEPTH:
                base = MAX_DEPTH  # cycle or pathological thread
                break
            chain.append(cur)
            cur = p
        for step, node in enumerate(reversed(chain), 1):
            cache[node] = base + step
        cache.setdefault(cur, base)
        return cache.get(cid, base)

    return pd.Series([depth_of(c) for c in df["id"]], index=df.index, name="depth")


def main():
    urls = shard_urls()
    print(f"comments subset: {len(urls)} shards", flush=True)

    df = load(urls)
    df["depth"] = depths(df)

    dist = df["depth"].value_counts().sort_index()
    total = len(df)

    print("\ndepth distribution")
    print(f"{'depth':>6}  {'comments':>10}  {'share':>8}")
    for d, n in dist.head(12).items():
        print(f"{d:>6}  {n:>10,}  {n / total:>8.4f}")
    if len(dist) > 12:
        tail = dist.iloc[12:].sum()
        print(f"{'12+':>6}  {tail:>10,}  {tail / total:>8.4f}")

    reply = (df["depth"] >= 1).sum()
    deep = (df["depth"] >= 2).sum()
    print(f"\nreplies (depth>=1)        {reply:>10,}  {reply / total:.4f}")
    print(f"sustained (depth>=2)      {deep:>10,}  {deep / total:.4f}")
    print(f"window                    {df.created_at.min()} -> {df.created_at.max()}")

    print("\ncomparison with our 12-day snapshot")
    print(f"{'':<22}{'archive':>12}{'snapshot':>12}")
    print(f"{'depth>=1':<22}{reply:>12,}{114780 + 1652 + 334:>12,}")
    print(f"{'depth>=2':<22}{deep:>12,}{1652 + 334:>12,}")

    out = DATA / "observatory_depth.csv"
    dist.rename("comments").to_frame().to_csv(out)
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
