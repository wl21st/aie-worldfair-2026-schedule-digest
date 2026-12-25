---
layout: default
title: "Special Topic: KV Cache & Prompt Caching"
description: "Curated digest of KV cache, prompt caching, cache-aware routing, and agent cost optimization talks from AI Engineer World's Fair 2026 and the AI Engineer YouTube channel."
---

# Special Topic: KV Cache & Prompt Caching

A curated index of talks and keynote excerpts covering **KV cache management**, **prompt/prefix caching**, **cache-aware routing**, **prefill/decode (P/D) disaggregation**, and **security implications**.

---

## 1. KV Cache & Caching Videos (AI Engineer Channel Snapshot)

Sorted by captured YouTube view count [1] [2]:

| Video | Thumbnail | Views | Duration | Feed Rank | World's Fair 2026 Playlist |
| --- | --- | ---: | ---: | ---: | --- |
| [Without Caching, Your AI Agent Costs 10x More — George Cameron, Artificial Analysis](https://www.youtube.com/watch?v=prGP0huECPo) [1] | <a href="https://www.youtube.com/watch?v=prGP0huECPo" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/prGP0huECPo/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 12,000 | 19m 43s | 135 | — |
| [KV Cache-Aware Routing and P/D Disaggregation on Kubernetes — Yuchen Fama & Ashish Kamra, Red Hat](https://www.youtube.com/watch?v=YXowceUKYJI) [1] [2] | <a href="https://www.youtube.com/watch?v=YXowceUKYJI" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/YXowceUKYJI/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 5,300 | 21m 48s | 508 | Yes |
| [Your KV Cache Can Spot Attacks on Your AI Agents — Ari Azarafrooz, Intrinsec AI](https://www.youtube.com/watch?v=1NWnSwCB4NM) [1] | <a href="https://www.youtube.com/watch?v=1NWnSwCB4NM" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/1NWnSwCB4NM/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 5,200 | 7m 12s | 89 | — |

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
