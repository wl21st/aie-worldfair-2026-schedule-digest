---
layout: default
title: "Special Topic: Sandbox & Agent Isolation"
description: "Curated digest of AI agent sandbox, microVM, code execution isolation, and cloud sandbox fleet talks from AI Engineer World's Fair 2026 and the AI Engineer YouTube channel."
---

# Special Topic: Sandbox & Agent Isolation

A curated index of talks and keynote excerpts covering **AI agent sandboxes**, **microVM isolation**, **network-level sandboxing**, **sandbox fleets**, and **lessons from running code-executing agents at scale**.

---

## 1. Sandbox & Isolation Videos (AI Engineer Channel Snapshot)

Sorted by captured YouTube view count [1] [2]:

| Video | Thumbnail | Views | Duration | Feed Rank | World's Fair 2026 Playlist |
| --- | --- | ---: | ---: | ---: | --- |
| [Sandboxes Aren't Optional: 4 Ways to Isolate Coding Agents — Robert Brennan, OpenHands](https://www.youtube.com/watch?v=iH_wV8BbS24) [1] [2] | <a href="https://www.youtube.com/watch?v=iH_wV8BbS24" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/iH_wV8BbS24/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 112,000 | 14m 23s | 262 | Yes |
| [From fork() to Fleet: Designing an Agent Sandbox Cloud — Abhishek Bhardwaj, OpenAI](https://www.youtube.com/watch?v=OqM67QG_Ikk) [1] [2] | <a href="https://www.youtube.com/watch?v=OqM67QG_Ikk" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/OqM67QG_Ikk/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 91,000 | 44m 34s | 727 | Yes |
| [Stop Giving Your Agent Tools. Give It a Sandbox — Mikyo King, Arize AI](https://www.youtube.com/watch?v=dAoOYFx7ZYw) [1] | <a href="https://www.youtube.com/watch?v=dAoOYFx7ZYw" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/dAoOYFx7ZYw/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 48,000 | 14m 38s | 170 | — |
| [Arrakis: How To Build An AI Sandbox From Scratch — Abhishek Bhardwaj, OpenAI](https://www.youtube.com/watch?v=wsFd22SL1s8) [1] | <a href="https://www.youtube.com/watch?v=wsFd22SL1s8" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/wsFd22SL1s8/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 21,000 | 40m 18s | 1320 | — |
| [Why AI Agents Should Have Their Own Sandbox — Philipp Schmid, Google DeepMind](https://www.youtube.com/watch?v=oWTEiYpxl80) [1] [2] | <a href="https://www.youtube.com/watch?v=oWTEiYpxl80" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/oWTEiYpxl80/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 9,100 | 20m 42s | 326 | Yes |
| [YOLO Mode, Safely: MicroVM Sandboxes for Any Agent — Rowan Christmas, Docker](https://www.youtube.com/watch?v=OE_lLNCNfQo) [1] [2] | <a href="https://www.youtube.com/watch?v=OE_lLNCNfQo" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/OE_lLNCNfQo/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 8,800 | 11m 35s | 367 | Yes |
| [What if the network was the sandbox? — Remy Guercio, Tailscale](https://www.youtube.com/watch?v=BM2JX9hqsVQ) [1] | <a href="https://www.youtube.com/watch?v=BM2JX9hqsVQ" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/BM2JX9hqsVQ/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 7,700 | 24m 29s | 845 | — |
| [Why, and how you need to sandbox AI-Generated Code? — Harshil Agrawal, Cloudflare](https://www.youtube.com/watch?v=AHtGAgQ0Q_Q) [1] | <a href="https://www.youtube.com/watch?v=AHtGAgQ0Q_Q" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/AHtGAgQ0Q_Q/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 7,200 | 38m 27s | 986 | — |
| [How I Learned to Stop Worrying and Love the Sandbox — Matt Brockman, E2B](https://www.youtube.com/watch?v=fz6-NS7qpZc) [1] [2] | <a href="https://www.youtube.com/watch?v=fz6-NS7qpZc" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/fz6-NS7qpZc/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 5,000 | 59m 33s | 349 | Yes |
| [1,000 Agent Tasks in a Sandbox: What Breaks When LLMs Run Code — Kevin Orellana, AWS](https://www.youtube.com/watch?v=k72eLcYpVys) [1] [2] | <a href="https://www.youtube.com/watch?v=k72eLcYpVys" target="_blank" rel="noopener" aria-label="Watch on YouTube"><img class="youtube-thumbnail" src="https://i.ytimg.com/vi/k72eLcYpVys/hqdefault.jpg" alt="YouTube thumbnail" loading="lazy"></a> | 3,200 | 15m 20s | 260 | Yes |

---

## 2. Key Takeaways from Local Keynote Transcripts (July 1) [3]

- **Sandboxing mutating & code-executing agents:** Production agent talks (OpenGov OG Assist) isolate file creation and code execution inside sandboxes while keeping humans in the loop for mutating operations.
- **Long-horizon tasks require sandboxes + evals:** Moving from 2025 single-loop web search to 2026 long-horizon tasks (running for hours) layers implementation, sandboxes, and evals on top of retrieval.
- **GPU sandboxes:** Emerging workloads require GPU-backed sandboxes so models can iterate on kernel/RL/ML code safely.
- **Cloud sandboxes for mobile development:** Ephemeral per-iteration VMs booting in under 30 seconds let coding agents build mobile apps and stream a live simulator right back to the developer's browser/IDE.

---

## 3. Related Special Topics

- [Special Topics Hub](./special-topics.html)
- [Agent Platform & Infrastructure](./agent-platform.html) — durable runtimes and control planes that orchestrate sandboxes.
- [Harness & Loop Engineering](./harness-loop-engineering.html) — harnesses connecting workers to shell/Python sandboxes.

---

## Sources

1. [AI Engineer YouTube Channel — Full Categorized Summary](../ai-engineer-youtube-channel-summary.html) (snapshot captured 2026-12-24 18:04 PST)
2. [World's Fair 2026 YouTube Videos](../ai-engineer-worlds-fair-2026-youtube-videos.html)
3. [July 1 raw keynote transcript](../raw/keynotes-20260701-full.md)
