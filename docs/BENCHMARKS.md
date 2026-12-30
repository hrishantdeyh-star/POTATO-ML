# Benchmarks and evaluation protocol

## Reading the numbers

All data are internally recorded experiments, not independent replication. A sampled RSS guard periodically measures process-tree memory and may overshoot. It does not constrain filesystem page cache, committed memory or whole-machine RAM. Decode t/s generally excludes prefill and first generated token; request-wall t/s measures prefill plus generation. Compare modes on the same host, prompt set, model and timing scope. Separate hardware sessions are not controlled speedups.

Storage ratio is original unique parameter bytes / measured candidate archive bytes for PRISM; exact-packed POTATO ratios use source checkpoint **file** bytes / measured pack bytes. Framed codec payload is not the same as deployable pack size. A greedy token match, exact logit hash match, weight byte equality and task-score retention are different outcomes.

## 1. PEX4: exact BF16 codec (PEX-EA5)

Qwen2-1.5B, 338 tensors, 3,087,428,608 original tensor bytes; 24,699,428,864 bits compared with zero mismatches reported by direct byte comparison and matching tensor hashes. Source weight file 3,087,467,144 B; complete source-free pack 2,444,539,070 B (1.263006× source-file ratio). This verifies the named original weight representation, not every possible BF16 input or cross-engine numerical result.

Same tensor payload chunks (645 blocks); encoded framing included; headers, tokenizer and per-tensor index excluded:

| Codec | Framed bytes | Ratio | Encode MB/s | Decode MB/s |
| --- | --- | --- | --- | --- |
| pex4 | 2,315,950,889 | 1.333 | 82.8 | 1057.6 |
| zstd | 2,408,258,533 | 1.282 | 302.0 | 553.9 |
| zipnn | Not completed | — | — | — |

PEX4 decoded about 1.91× faster than the tested zstd 0.25.0 setup, but encoded substantially slower. ZipNN did not complete; no performance comparison with it is established. MB/s uses decimal byte units. No claim of near-optimal compression or best codec.

## 2. Exact-packed CPU model tests (POT-SPLIT)

| Model | Source file bytes | Pack bytes | Ratio | Runtime disk bytes |
| --- | --- | --- | --- | --- |
| Qwen2-1.5B | 3,087,467,144 | 2,444,539,070 | 1.2630 | 2,444,539,070 |
| Qwen2-7B | 15,231,271,872 | 11,710,620,110 | 1.3006 | 11,710,620,110 |
| OLMoE 6.9B | 13,838,721,960 | 10,226,934,242 | 1.3532 | 24,065,656,202 |
| Qwen1.5-MoE 14.3B | 28,632,144,944 | 21,644,654,208 | 1.3228 | 21,644,654,208 |

OLMoE kept both source and pack; its actual disk requirement exceeded original alone. Four separate CPU sessions, four logical CPU lanes, two strict attempts each.

| Model | Raw t/s | POTATO t/s | Peak RSS MiB | Greedy vs raw | Logit hashes vs raw |
| --- | --- | --- | --- | --- | --- |
| Qwen2-1.5B | 0.451 | 0.479 | 763.9 | 54/54 | 54/54 |
| Qwen2-7B | 0.192 | 0.228 | 741.3 | 52/52 | 52/52 |
| OLMoE 6.9B | 0.273 | 0.725 | 177.9 | 54/54 | 1/54 |
| Qwen1.5-MoE 14.3B | 0.281 | 0.458 | 620.1 | 54/54 | 54/54 |

Raw and POTATO each completed 2/2 at 768 MiB for every model; tested llama.cpp BF16 and Q4 each stopped 0/2. Parity counts above are one tested short panel per model; repeats reuse prompts. OLMoE did not match raw logits exactly. Relaxed-memory contests below are distinct, not strict-cap runs.

| Model | Relaxed cap MiB | POTATO t/s | llama.cpp BF16 t/s | llama.cpp Q4 t/s | Q4 peak RSS MiB |
| --- | --- | --- | --- | --- | --- |
| Qwen2-1.5B | 6144 | 0.465 | 6.152 | 14.876 | 1656.2 |
| Qwen2-7B | 18432 | 0.204 | 1.428 | 3.617 | 7555.0 |
| OLMoE 6.9B | 18432 | 0.812 | 6.889 | 15.518 | 7122.7 |
| Qwen1.5-MoE 14.3B | 28617 | 0.420 | 0.997 | 7.393 | 14219.0 |

**llama.cpp wins relaxed-memory throughput in these tests.** Different math/precision and native kernels; no quality equivalence inferred from speed. Guard stops do not prove impossibility with other configurations.

## 3. EA5 equal-cap CPU comparison (POT-EA5)

| Cap MiB | Arm | Completed | Median decode t/s | Peak sampled RSS MiB |
| --- | --- | --- | --- | --- |
| 768 | raw | 2/2 | 0.295 | 180.2 |
| 768 | potato | 2/2 | 0.382 | 756.2 |
| 768 | prism | 2/2 | 0.027 | 366.3 |
| 768 | llama_bf16 | 0/2 | — | 2160.6 |
| 768 | llama_q4 | 0/2 | — | 1048.8 |
| 768 | hf_bf16 | 0/2 | — | 855.4 |
| 2048 | potato | 0/2 | — | 2058.4 |
| 2048 | prism | 2/2 | 0.048 | 1649.1 |
| 2048 | llama_bf16 | 0/2 | — | 3052.3 |
| 2048 | llama_q4 | 2/2 | 12.978 | 1648.7 |
| 2048 | hf_bf16 | 0/2 | — | 2159.5 |
| 4096 | potato | 2/2 | 0.579 | 3517.2 |
| 4096 | prism | 2/2 | 0.300 | 3057.3 |
| 4096 | llama_bf16 | 2/2 | 4.753 | 3067.8 |
| 4096 | llama_q4 | 2/2 | 13.097 | 1648.7 |
| 4096 | hf_bf16 | 2/2 | 3.677 | 3447.2 |
| 8192 | potato | 2/2 | 0.522 | 3517.4 |
| 8192 | prism | 2/2 | 0.953 | 5995.2 |
| 8192 | llama_bf16 | 2/2 | 4.484 | 3067.5 |
| 8192 | llama_q4 | 2/2 | 12.998 | 1648.7 |
| 8192 | hf_bf16 | 2/2 | 3.753 | 3447.6 |

This is Qwen2-1.5B on the same host; original/exact and lossy paths are not rate/quality matched. Not all competitors ran: Magnitude, AirLLM, PowerInfer, KTransformers, Strata, LookAtMyQuant, GPTQ, AWQ, SqueezeLLM and TurboQuant were pending, not defeated. Codec comparisons and KV-cache compression are separate tasks.

## 4. Integrated EA4, EA6 and EA7 (POT-EA4/6/7)

| EA4 Qwen R9 mode | Warm decode t/s | Peak warm RSS GiB | 4-thread tested equality |
| --- | --- | --- | --- |
| BF16 R9 control | 1.129 | — | Reference |
| adaptive_fixed | 0.894 | 2.937 | Yes |
| fp32_resident | 1.914 | 5.811 | Yes |

AMD EPYC 7B12, four threads; two repeated prompts. FP32 resident 1.696× reference speed and 2.140× adaptive speed, at more RAM. 50/50 tested candidate logit hashes across five 4-thread trials; two matching retrieval probes. Single-thread trials failed exact logit hashes (0/10 per trial), despite matching greedy tokens. Cold adaptive 0.219 t/s, initial text prefill ~43 s. R9 is lossy; matching R9 does not prove original-model equivalence.

### EA6: recorded arms

| Cap MiB | Arm | Trial | Decode t/s | Request wall t/s | Peak RSS MiB |
| --- | --- | --- | --- | --- | --- |
| 768 | raw | 0 | 0.369 | 0.300 | 180.1 |
| 8192 | prism_reference | 0 | 0.535 | 0.328 | 3045.6 |
| 2048 | potato | 0 | 0.656 | 0.433 | 1875.3 |
| 768 | prism | 0 | 0.054 | 0.040 | 577.7 |
| 8192 | potato | 0 | 2.654 | 0.896 | 3125.3 |
| 8192 | prism | 0 | 1.089 | 0.198 | 5996.6 |
| 768 | potato | 0 | 0.386 | 0.289 | 593.0 |
| 2048 | prism | 0 | 0.063 | 0.046 | 950.6 |
| 4096 | potato | 0 | 1.433 | 0.661 | 3125.7 |
| 4096 | prism | 0 | 0.527 | 0.151 | 3052.9 |
| 2048 | potato | 1 | 0.677 | 0.460 | 1875.2 |
| 768 | prism | 1 | 0.056 | 0.041 | 577.7 |
| 8192 | potato_old | 0 | 0.527 | 0.462 | 3517.2 |
| 8192 | prism_old | 0 | 1.181 | 0.638 | 6002.7 |

Full gate status: potato 2g recovery = true, low r9 improved = false, potato high ram improved = true, prism high ram improved = false, all candidate runs exact = true.

### EA7: recorded arms

| Cap MiB | Arm | Trial | Decode t/s | Request wall t/s | Peak RSS MiB |
| --- | --- | --- | --- | --- | --- |
| 768 | potato | 0 | 0.379 | 0.278 | 593.1 |
| 2048 | control | 0 | 0.061 | 0.042 | 952.1 |
| 2048 | native | 0 | 0.376 | 0.196 | 980.7 |
| 2048 | archive_native | 0 | 0.378 | 0.173 | 979.2 |
| 768 | native | 0 | 0.215 | 0.140 | 579.2 |
| 768 | control | 0 | 0.053 | 0.038 | 577.7 |
| 768 | archive_native | 0 | 0.127 | 0.084 | 580.8 |
| 2048 | potato | 0 | 0.631 | 0.395 | 1875.6 |
| 8192 | potato | 0 | 2.530 | 0.868 | 3125.6 |

Full gate status: all arms exact = true, archive 2g faster = true, archive low usable = false, exact pack 2g usable = false.

EA7 native decoder reported 1,543,714,304 matching BF16 words and zero mismatches against frozen **lossy R9**, not original weights. Two-prompt tests, no fresh competitor timing; no guarantee of user experience or generalized correctness.

## 5. OLMoE EA8 and EA9 (POT-EA8/9)

### EA8 individual trials

| Cap MiB | Mode | Trial | All decode t/s | Stress decode t/s | Request wall t/s | Peak RSS MiB |
| --- | --- | --- | --- | --- | --- | --- |
| 768 | raw | 0 | 0.333 | 0.338 | 0.241 | 104.6 |
| 768 | crc4 | 0 | 1.405 | 1.697 | 0.666 | 190.0 |
| 768 | cache | 0 | 1.537 | 1.546 | 0.716 | 579.1 |
| 768 | cache | 1 | 1.527 | 1.537 | 0.722 | 565.1 |
| 768 | crc4 | 1 | 1.390 | 1.245 | 0.664 | 186.6 |
| 1536 | crc4 | 0 | 1.688 | 1.755 | 0.655 | 189.5 |
| 1536 | cache | 0 | 1.487 | 1.582 | 0.705 | 1234.7 |
| 1536 | cache | 1 | 1.551 | 1.564 | 0.721 | 1210.9 |
| 1536 | crc4 | 1 | 1.763 | 1.764 | 0.753 | 190.4 |

| Cap MiB | Baseline median stress | Cache median stress | Relative change | Screen passed |
| --- | --- | --- | --- | --- |
| 768 | 1.471 | 1.541 | +4.8% | False |
| 1536 | 1.760 | 1.573 | -10.6% | False |

### EA9 individual trials

| Cap MiB | Mode | Trial | All decode t/s | Stress decode t/s | Request wall t/s | Peak RSS MiB |
| --- | --- | --- | --- | --- | --- | --- |
| 768 | crc4 | 0 | 1.189 | 1.541 | 0.502 | 188.7 |
| 768 | cache | 0 | 1.881 | 1.980 | 0.716 | 585.7 |
| 768 | cache | 1 | 1.912 | 1.929 | 0.777 | 577.9 |
| 768 | crc4 | 1 | 1.925 | 1.940 | 0.800 | 189.2 |
| 1536 | crc4 | 0 | 1.930 | 1.943 | 0.795 | 188.5 |
| 1536 | cache | 0 | 2.022 | 2.160 | 0.810 | 1430.7 |
| 1536 | cache | 1 | 1.564 | 1.451 | 0.632 | 1449.0 |
| 1536 | crc4 | 1 | 1.739 | 1.895 | 0.705 | 189.4 |

| Cap MiB | Baseline median stress | Cache median stress | Relative change | Screen passed |
| --- | --- | --- | --- | --- |
| 768 | 1.740 | 1.955 | +12.3% | False |
| 1536 | 1.919 | 1.805 | -5.9% | False |

EA9: all eight arms completed; four cache candidates matched 200/200 stored logit hashes and token positions vs same packed reference. EA8 raw-vs-packed greedy parity 50/50, raw hash parity 1/50; EA9 did not rerun raw parity. No independent inference rerun in this audit. Intel Xeon 2.20 GHz, four CPU lanes, ~31.35 GiB host memory; no delegated cgroup. EA9 source 13,838,721,960 B, pack 10,226,934,242 B; actual runtime disk 24,068,066,318 B. Prefill remains substantial; speed and memory depend on host. Cache arms missed 3 t/s and 20% stress improvement targets.

## 6. PRISM storage & quality (PRI-R9-R12D)

### Qwen2-1.5B

| Method | Serialized bytes | Ratio | MC correct | Original-correct kept | Lost / gained | PPL ratio |
| --- | --- | --- | --- | --- | --- | --- |
| original | 3,087,428,608 | 1.0000 | 73/112 | 73/73 | 0 / 0 | 1.0000 |
| R9 | 765,254,198 | 4.0345 | 72/112 | 69/73 | 4 / 3 | 1.1263 |
| Q3_K_S | 757,412,604 | 4.0763 | 69/112 | 65/73 | 8 / 4 | 1.2007 |
| Q2_K | 663,622,353 | 4.6524 | 62/112 | 55/73 | 18 / 7 | 1.6403 |

| Method | ARC /32 | Code /16 | HellaSwag /32 | Math /16 | Retrieval /16 |
| --- | --- | --- | --- | --- | --- |
| original | 17 | 5 | 23 | 12 | 16 |
| R9 | 16 | 5 | 24 | 12 | 15 |
| Q3_K_S | 17 | 5 | 21 | 10 | 16 |
| Q2_K | 16 | 5 | 22 | 7 | 12 |

### SmolLM2-135M

| Method | Serialized bytes | Ratio | MC correct | Original-correct kept | Lost / gained | PPL ratio |
| --- | --- | --- | --- | --- | --- | --- |
| original | 269,030,016 | 1.0000 | 42/112 | 42/42 | 0 / 0 | 1.0000 |
| R9 | 66,814,075 | 4.0265 | 36/112 | 28/42 | 14 / 8 | 1.7842 |
| Q4_0 | 86,537,577 | 3.1088 | 45/112 | 35/42 | 7 / 10 | 1.2440 |

| Method | ARC /32 | Code /16 | HellaSwag /32 | Math /16 | Retrieval /16 |
| --- | --- | --- | --- | --- | --- |
| original | 10 | 4 | 17 | 6 | 5 |
| R9 | 9 | 5 | 15 | 6 | 1 |
| Q4_0 | 12 | 3 | 17 | 6 | 7 |

Frozen panel: 112 custom multiple-choice items plus 16 WikiText documents per model. Per-item correctness and token-weighted PPL ratios recomputed from original records. Qwen R9 72/112 = 64.29% absolute; 72/73 = 98.63% relative score, while 69/73 = 94.52% original-correct retention. All 16 language documents worsened. Qwen R9 PPL 12.63% worse than original, 6.20% lower than Q3_K_S, 31.33% lower than Q2_K. Exact paired McNemar p-values .60724 and .08716 vs Q3_K_S and Q2_K respectively: no statistically established advantage. All three serialized Qwen candidates fit common 771,857,152-byte cap but differ in size. GGUF archive rows include serialized package, not native GGUF bytes (see aggregate JSON). Smol Q4_0 was larger than the 4× cap and obtained higher score; R9 retrieval 1/16 vs original 5/16. No claim of universal superiority, standard full-suite accuracy, or zero regression.

R9 exact repacking saved 6,597,434 B (Qwen) and 316,703 B (Smol) without modifying the previously quantized weights. It did not restore original full precision. Competitor quality was evaluated via reconstructed model weights, not native inference throughput.

## 7. What remains to be compared

Lossless codecs should be compared at identical tensor and complete-artifact scopes. Runtime comparison requires the identical checkpoint, prompt/context, threads, cold/warm treatment and real memory constraints, with total host cache and disk/transfer accounting. Quantization comparison requires equal actual byte rates, separate per-capability losses, independent holdout and matched precision. Planned third-party tests are not evidence of a win. No universal support claim.

## 8. Recovered historical GPU evidence (POT-GPU-HIST)

Historical FP16 OLMoE T4 tests used two short prompts. R7 selective: 14.129× allocated VRAM reduction, 0.750 t/s vs 4.521 resident; speed gate failed. R11 best recorded exact 10× arm: 12.666×, 2.693 t/s vs 4.510 resident; speed gate failed. R12 direct decode: 12.665800× = 13,852,897,792 B (13,211.153 MiB) resident reference / 1,093,724,672 B (1,043.057 MiB) POTATO peak allocated CUDA tensor memory, measured via PyTorch max_memory_allocated; neither value is a model file size or total GPU/system memory. Median decode was 3.669 t/s vs 4.814 resident, excluding prefill (eight post-prefill decode iterations per timed trial); median prefill was 2.679 s vs 0.306 s resident. Sampled host RSS was 3,202.9 MiB. Its historical speed gate passed, and all 5,165,312 compared logit values and 16/16 token positions matched; additional prompt checks are not a capability benchmark. No physical 8 GB test or current integrated GPU certification. Host memory/page cache and transfer remain separate costs. A separate historical 60.52× allocated-VRAM claim at 2.851 t/s remains archival-only pending its exact original evidence.
