#!/usr/bin/env python3
"""Fetch real YouTube likes/comments/duration/views via yt-dlp and rank Special Topic pages.

Composite Score (0-100) per sub-topic, equal 25% weights:
  - Title Shannon entropy (bits/char over lowercased alphanumeric characters)
  - log1p(duration_seconds)
  - log1p(like_count)
  - log1p(comment_count)
"""
from __future__ import annotations

import json
import math
import re
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE_PATH = ROOT / "raw" / "youtube-special-topics-metrics.json"
DIGEST_FILES = [
    ROOT / "digest" / "software-factory.md",
    ROOT / "digest" / "harness-loop-engineering.md",
    ROOT / "digest" / "eval.md",
    ROOT / "digest" / "rsi.md",
    ROOT / "digest" / "kv-cache.md",
    ROOT / "digest" / "agent-platform.md",
    ROOT / "digest" / "sandbox.md",
    ROOT / "digest" / "open-models.md",
    ROOT / "digest" / "post-training.md",
]

YT_ID_RE = re.compile(r"https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]+)")
MD_LINK_RE = re.compile(r"\[(.*?)\]\((https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]+))\)")


def title_entropy(title: str) -> float:
    cleaned = "".join(ch.lower() for ch in title if ch.isalnum())
    if not cleaned:
        return 0.0
    counts = Counter(cleaned)
    n = len(cleaned)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def parse_duration(s: str) -> int:
    s = s.strip()
    total = 0
    for val, unit in re.findall(r"(\d+)\s*([hms])", s):
        v = int(val)
        if unit == "h":
            total += v * 3600
        elif unit == "m":
            total += v * 60
        else:
            total += v
    return total


def fmt_duration(seconds: int | None) -> str:
    if seconds is None:
        return "—"
    seconds = int(seconds)
    h, rem = divmod(seconds, 3600)
    m, sec = divmod(rem, 60)
    if h:
        return f"{h}h {m:02d}m {sec:02d}s"
    return f"{m}m {sec:02d}s"


def fmt_int(val: int | None) -> str:
    if val is None:
        return "—"
    return f"{int(val):,}"


def fetch_one(vid: str) -> tuple[str, dict]:
    url = f"https://www.youtube.com/watch?v={vid}"
    cmd = ["yt-dlp", "-j", "--no-warnings", "--skip-download", "--no-playlist", url]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=35)
        if proc.returncode == 0 and proc.stdout.strip():
            data = json.loads(proc.stdout.splitlines()[0])
            return vid, {
                "title": data.get("title"),
                "view_count": data.get("view_count"),
                "like_count": data.get("like_count"),
                "comment_count": data.get("comment_count"),
                "duration": data.get("duration"),
            }
        return vid, {"error": (proc.stderr or "failed").strip()[:120]}
    except Exception as exc:
        return vid, {"error": str(exc)[:120]}


def load_cache() -> dict[str, dict]:
    if CACHE_PATH.exists():
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    return {}


def save_cache(cache: dict[str, dict]) -> None:
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    CACHE_PATH.write_text(json.dumps(cache, indent=2, sort_keys=True), encoding="utf-8")


def parse_table_rows(text: str) -> list[dict]:
    rows = []
    seen = set()
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        m = MD_LINK_RE.search(line)
        if not m:
            continue
        title, url, vid = m.group(1), m.group(2), m.group(3)
        if vid in seen:
            continue
        seen.add(vid)
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        # Extract fallback views/duration/feed_rank from existing cells
        feed_rank = "—"
        dur_str = "—"
        views_fallback = None
        for c in cells:
            if re.fullmatch(r"\d+[hm](?:\s+\d+[ms])*", c):
                dur_str = c
            elif re.fullmatch(r"\d{1,4}", c):
                feed_rank = c
            elif re.fullmatch(r"[\d,]+", c) and int(c.replace(",", "")) >= 500:
                if views_fallback is None:
                    views_fallback = int(c.replace(",", ""))
        # Find video cell containing markdown link + citations
        video_cell = next((c for c in cells if MD_LINK_RE.search(c)), f"[{title}]({url})")
        rows.append(
            {
                "vid": vid,
                "title": title,
                "video_cell": video_cell,
                "views_fallback": views_fallback,
                "dur_fallback": parse_duration(dur_str) if dur_str != "—" else None,
                "feed_rank": feed_rank,
            }
        )
    return rows


def norm_values(vals: list[float | None]) -> list[float]:
    present = [v for v in vals if v is not None]
    if not present:
        return [0.0 for _ in vals]
    lo, hi = min(present), max(present)
    if hi == lo:
        return [1.0 if v is not None else 0.0 for v in vals]
    return [((v - lo) / (hi - lo)) if v is not None else 0.0 for v in vals]


def main() -> None:
    cache = load_cache()
    all_vids: list[str] = []
    per_file_rows: dict[Path, list[dict]] = {}

    for fp in DIGEST_FILES:
        text = fp.read_text(encoding="utf-8")
        rows = parse_table_rows(text)
        per_file_rows[fp] = rows
        for r in rows:
            if r["vid"] not in all_vids:
                all_vids.append(r["vid"])

    to_fetch = [v for v in all_vids if v not in cache or "error" in cache[v]]
    print(f"Total unique videos: {len(all_vids)} | To fetch via yt-dlp: {len(to_fetch)}")

    if to_fetch:
        ok = 0
        fail = 0
        with ThreadPoolExecutor(max_workers=10) as ex:
            futs = {ex.submit(fetch_one, v): v for v in to_fetch}
            for i, fut in enumerate(as_completed(futs), 1):
                vid, info = fut.result()
                cache[vid] = info
                if "error" in info:
                    fail += 1
                else:
                    ok += 1
                if i % 20 == 0 or i == len(to_fetch):
                    print(f"  progress: {i}/{len(to_fetch)} (ok={ok}, fail={fail})")
                    save_cache(cache)
        save_cache(cache)

    # Rewrite each file's video table(s) ranked by composite score
    ranking_note = (
        "> **Ranking formula:** `Score` (0–100) combines four equally weighted (25% each), "
        "within-topic min-max normalized signals: **title Shannon entropy** (bits/char), "
        "`log1p(duration_seconds)`, `log1p(like_count)`, and `log1p(comment_count)`. "
        "Likes, comments, views, and durations were fetched live via `yt-dlp` and cached in "
        "`raw/youtube-special-topics-metrics.json`."
    )

    for fp in DIGEST_FILES:
        rows = per_file_rows[fp]
        enriched = []
        for r in rows:
            meta = cache.get(r["vid"], {})
            views = meta.get("view_count") if "error" not in meta else None
            if views is None:
                views = r["views_fallback"]
            likes = meta.get("like_count") if "error" not in meta else None
            comments = meta.get("comment_count") if "error" not in meta else None
            dur = meta.get("duration") if "error" not in meta else None
            if dur is None:
                dur = r["dur_fallback"]
            ent = title_entropy(meta.get("title") or r["title"])
            enriched.append(
                {
                    **r,
                    "views": views,
                    "likes": likes,
                    "comments": comments,
                    "duration": dur,
                    "entropy": ent,
                }
            )

        n_ent = norm_values([e["entropy"] for e in enriched])
        n_dur = norm_values([math.log1p(e["duration"]) if e["duration"] is not None else None for e in enriched])
        n_likes = norm_values([math.log1p(e["likes"]) if e["likes"] is not None else None for e in enriched])
        n_comments = norm_values([math.log1p(e["comments"]) if e["comments"] is not None else None for e in enriched])

        for i, e in enumerate(enriched):
            e["score"] = 100.0 * (n_ent[i] + n_dur[i] + n_likes[i] + n_comments[i]) / 4.0

        enriched.sort(key=lambda x: (-x["score"], -(x["views"] or 0)))

        # Build markdown table
        table_lines = [
            ranking_note,
            "",
            "| Rank | Score | Video | Thumbnail | Views | Likes | Comments | Duration | Entropy | Feed Rank |",
            "| ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
        for rank, e in enumerate(enriched, 1):
            vid = e["vid"]
            thumb = (
                f'<a href="https://www.youtube.com/watch?v={vid}" '
                f'target="_blank" rel="noopener" aria-label="Watch on YouTube">'
                f'<img class="youtube-thumbnail" '
                f'src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" '
                f'alt="YouTube thumbnail" loading="lazy"></a>'
            )
            table_lines.append(
                f"| {rank} | {e['score']:.1f} | {e['video_cell']} | {thumb} | "
                f"{fmt_int(e['views'])} | {fmt_int(e['likes'])} | {fmt_int(e['comments'])} | "
                f"{fmt_duration(e['duration'])} | {e['entropy']:.2f} | {e['feed_rank']} |"
            )

        # Preserve frontmatter, intro, and sections after the video table(s)
        orig = fp.read_text(encoding="utf-8")
        # Split on first "## 1." and the next "---" section divider after the tables
        m_start = re.search(r"^## 1\..*$", orig, re.MULTILINE)
        if not m_start:
            print(f"SKIP (no ## 1.): {fp.name}")
            continue
        header = orig[: m_start.start()].rstrip()
        after_h1 = orig[m_start.end() :]
        # Find the "## 2." or "## 3." section that is NOT a video table
        m_next = re.search(r"^## [23]\.\s+(?!Software Factory Videos).*$", after_h1, re.MULTILINE)
        footer = after_h1[m_next.start() :].lstrip() if m_next else ""

        new_heading = m_start.group(0)
        if fp.name == "software-factory.md":
            new_heading = "## 1. Ranked Software Factory & Dark Factory Videos"
            # Note: keep Dark Factory table merged cleanly inside ranked table
        new_content = (
            f"{header}\n\n{new_heading}\n\n"
            + "\n".join(table_lines)
            + ("\n\n---\n\n" + footer if footer else "\n")
        )
        fp.write_text(new_content, encoding="utf-8")
        print(
            f"Wrote {fp.name}: {len(enriched)} rows | "
            f"top={enriched[0]['score']:.1f} ({enriched[0]['title'][:42]})"
        )


if __name__ == "__main__":
    main()
