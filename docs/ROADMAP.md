# Development roadmap

These are proposed gates, not observed results.

| Phase | Work | Exit evidence |
|---|---|---|
| Stage 1 — research showcase | Freeze results, disclose limitations, preserve raw records privately | Review and explicit owner approval before any public posting |
| Stage 2 — hardware qualification | Physical 8/16/32 GB Windows/Linux tests; controlled RSS, committed/available RAM, process tree, OS cache/pagefile, disk throughput; separately verify CPU and GPU | Repeatable completion under real enforced resource budgets; no unexplained parity failures; cold/warm and long-context measurements |
| Stage 2 — runtime performance | Profile transport, materialization and compute; test low-memory vs resident modes | Same-host comparisons with confidence intervals; 3 decode t/s is an engineering screening target, not a consumer usability guarantee |
| Stage 2 — codec | Independent bytewise round-trip; matched compression/decompression against zstd, ZipNN and other appropriate codecs | Release-grade package accounting, malformed-input handling, repeatable results on additional architectures |
| Stage 2 — PRISM research | Freeze R9; independent held-out quality across model sizes; rate-matched GGUF, GPTQ, AWQ and suitable others | Per-domain retention, original-correct losses, NLL/PPL, native bytes and statistical uncertainty; do not tune on held-out panel |
| Stage 3 — potential technical alpha | Security, licenses, third-party distribution rights and contributor ownership checks | Explicit approval; hardware-verified artifacts, limited supported configurations; no universal guarantee |

DeepSeek-family, larger dense and additional MoE architectures are future qualification targets, not supported models today. Live pressure-driven switching is not yet physically qualified. Historical allocated GPU VRAM figures do not certify total-system memory. Market demand, willingness to pay and licensing arrangements remain unvalidated.
