# POTATO ML | PEX4 | PRISM

**Research showcase • December 2026 • CPU and historical GPU experiments, not a downloadable inference product**

Can local AI operate with much less resident memory while preserving the information in its model weights? This project studies storage compression, low-residency execution and accuracy-sensitive compression as separate problems.

| Research asset | What it addresses | Strongest measured result |
|---|---|---|
| **PEX4** | Exact BF16 storage codec | Qwen2-1.5B: 24,699,428,864 original tensor bits compared, zero reported mismatches; 1.263× complete source-free pack ratio. Separate framed-payload test: 1.333×, 1,057.6 MB/s decoding. [PEX-EA5](audit/records/PEX-EA5.json) |
| **POTATO ML** | Memory-constrained model inference | OLMoE 6.9B: EA9 streaming run 1.930 overall decode tokens/s at 188.5 MiB sampled process-tree RSS; higher-memory cache run 2.160 stress decode tokens/s at 1,430.7 MiB. [POT-EA9](audit/records/POT-EA9.json) |
| **PRISM** | Full-model lossy storage compression | Qwen2-1.5B 4.0345×: 72/112 correct vs original 73/112, 69/73 original-correct retained. SmolLM2-135M 4.0265×: 36/112 vs 42/112. [PRI-R9-R12D](audit/records/PRI-R9-R12D.json) |

These are not universal accuracy, total physical RAM, or independent replication claims. EA9 was a Linux Kaggle CPU experiment on four logical lanes with about 31.35 GiB host RAM; filesystem page cache was not included in process RSS. The 2.160 t/s value is a stress-workload peak, not the low-memory rate or normal request throughput. PRISM is **lossy** relative to original weights; exact repacking does not recover original-model accuracy.

**Historical GPU evidence (R12, NVIDIA T4, FP16 OLMoE):** R12 direct decode: 12.665800× = 13,852,897,792 B (13,211.153 MiB) resident reference / 1,093,724,672 B (1,043.057 MiB) POTATO peak allocated CUDA tensor memory, measured via PyTorch max_memory_allocated; neither value is a model file size or total GPU/system memory. Median decode was 3.669 t/s vs 4.814 resident, excluding prefill (eight post-prefill decode iterations per timed trial); median prefill was 2.679 s vs 0.306 s resident. Sampled host RSS was 3,202.9 MiB. Tested 5,165,312/5,165,312 logit values and 16/16 token positions matched. Host caching/transfer costs remain; not physical 8 GB or integrated GPU qualification. The separate 60.52× PINNED B result remains archival-only with incomplete original records. [POT-GPU-HIST](audit/records/POT-GPU-HIST.json)

## What works, and what doesn't

- Under the same **768 MiB sampled RSS guard**, four exact-packed dense/MoE model experiments completed 2/2 attempts each. The raw streaming control also completed 2/2; tested llama.cpp BF16 and Q4 configurations stopped 0/2 on each. This is a measured trade-off, not proof of a hard whole-system cap or universal runtime superiority.
- EA9 candidate cache arms achieved 200/200 exact logit-hash comparisons to the **packed** reference (four repeated comparisons). EA8 found 50/50 greedy tokens but only 1/50 matching logit hashes vs original/raw execution. Those are different references.
- Mature llama.cpp CPU configurations were much faster in relaxed-memory comparisons. EA9 failed its 3 t/s and 20% stress-speed-improvement gates.
- PRISM's strict zero-regression goal failed; no claim of 100% LLM capability retention at 4×. PEX4's exact weight restoration is not proof of universal runtime numerical equality.

## Explore the evidence

- [Benchmarks and competitive controls](docs/BENCHMARKS.md)
- [Research history and failed experiments](docs/RESEARCH_HISTORY.md)
- [Qualification roadmap](docs/ROADMAP.md)
- [Integrity audit and machine-readable aggregate records](audit/README.md)
- [Security and disclosure](SECURITY.md) · [Collaboration](COLLABORATION.md)

This is a research disclosure, not a product release. No runtime source, packer, model weights, proprietary calibration code or binaries are distributed. No download, tester invitation or commercial availability is promised. Independent reproduction remains a separate qualification step.
