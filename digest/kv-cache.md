---
layout: default
title: "Special Topic: KV Cache & Prompt Caching"
description: "Curated digest of KV cache, prompt caching, cache-aware routing, and agent cost optimization talks from AI Engineer World's Fair 2026 and the AI Engineer YouTube channel."
---

# Special Topic: KV Cache & Prompt Caching

A curated index of talks and keynote excerpts covering **KV cache management**, **prompt/prefix caching**, **cache-aware routing**, **prefill/decode (P/D) disaggregation**, and **security implications**.

---

## Topic Summary

| Topic Rank | Videos Listed | Total Views | Top Video Views | Total Likes | Total Comments | Avg Title Entropy |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| #9 of 9 | 3 | 23,224 | 12,649 | 134 | 7 | 3.97 |

---

## 1. KV Cache & Caching Videos (AI Engineer Channel Snapshot)

> **Ranking formula:** `Score` (0–100) combines four equally weighted (25% each), within-topic min-max normalized signals: **title Shannon entropy** (bits/char), `log1p(duration_seconds)`, `log1p(like_count)`, and `log1p(comment_count)`. Likes, comments, views, and durations were fetched live via `yt-dlp` and cached in `raw/youtube-special-topics-metrics.json`.

| Rank | Score | Video | Thumbnail | Views | Likes | Comments | Duration | Entropy | Feed Rank |
| ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 96.1 | [Without Caching, Your AI Agent Costs 10x More — George Cameron, Artificial Analysis](https://www.youtube.com/watch?v=prGP0huECPo) [1] | <a href="https://www.youtube.com/watch?v=prGP0huECPo" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/prGP0huECPo/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 12,649 | 76 | 5 | 19m 42s | 4.03 | 135 |
| 2 | 54.8 | [KV Cache-Aware Routing and P/D Disaggregation on Kubernetes — Yuchen Fama & Ashish Kamra, Red Hat](https://www.youtube.com/watch?v=YXowceUKYJI) [1] [2] | <a href="https://www.youtube.com/watch?v=YXowceUKYJI" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/YXowceUKYJI/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 5,302 | 32 | — | 21m 47s | 4.05 | 508 |
| 3 | 0.0 | [Your KV Cache Can Spot Attacks on Your AI Agents — Ari Azarafrooz, Intrinsec AI](https://www.youtube.com/watch?v=1NWnSwCB4NM) [1] | <a href="https://www.youtube.com/watch?v=1NWnSwCB4NM" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/1NWnSwCB4NM/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 5,273 | 26 | 2 | 7m 11s | 3.81 | 89 |

---

## 2. Key Takeaways from Local Keynote Transcripts

- **Cost driver for agentic tasks (`raw/keynotes-20260701-full.md`) [3]:** Lists four primary drivers of agentic task cost—token price, number of turns in the trajectory, token efficiency, and **"last but potentially most important, the impact of prompt caching."** Also notes that high total input-token counts (e.g., Codex spawning many sub-agents) are heavily cushioned by input caching rather than full prefill/output pricing.
- **Open models can cache too (`raw/keynotes-20260630-full.md`) [4]:** Emphasizes that caching to skip repeated context prefill is not exclusive to closed labs—teams hosting open models on dedicated compute get the same KV caching benefit; final user pricing is a business/API-deal decision rather than a technical barrier.
- **Distributed KV cache latency (`raw/keynotes-20260702-full.md`) [5]:** Notes that checking whether an entry exists in a distributed KV cache (and barrier synchronization across compute) is sensitive to round-trip network latency rather than just raw throughput.
- **Local inference memory bottleneck (`raw/keynotes-20260702-full.md`) [5]:** Explains that when running models on-device, the KV cache stores conversation history and grows with context length—pushing context far enough can make the KV cache larger than the model weights themselves.

---

## Sources

1. [AI Engineer YouTube Channel — Full Categorized Summary](../ai-engineer-youtube-channel-summary.html) (snapshot captured 2026-12-24 18:04 PST)
2. [World's Fair 2026 YouTube Videos](../ai-engineer-worlds-fair-2026-youtube-videos.html)
3. [July 1 raw keynote transcript](../raw/keynotes-20260701-full.md)
4. [June 30 raw keynote transcript](../raw/keynotes-20260630-full.md)
5. [July 2 raw keynote transcript](../raw/keynotes-20260702-full.md)
