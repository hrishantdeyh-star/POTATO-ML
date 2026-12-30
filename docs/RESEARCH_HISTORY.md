# Research history: progress and falsifications

## Earlier work — historical record, not current qualification

The original program targeted high compression with no post-compression training and capability retention. Small digit-network experiments and projection-only work identified both redundancy and abrupt failure at aggressive compression. The historical 20–30× whole-model GPU-memory objective was not established. Selected K-projection compression approached 20–23× in archival reports, but only for a subset of weights, with capability losses; this is not a whole-model claim. Extreme whole-model experiments suffered generation collapse. A recovered early local 14× K/V diagnostic reduced mean NMSE from 0.22481 to 0.15886 and passed its local gate; it did not validate whole-model quality. A 14.2186× whole-model archive covered 339 tensors but quality and runtime VRAM were unverified. CP07 local projection probes improved many errors with some regressions. Historical V/Q/O coverage remains incomplete; no unsupported ratio is assigned. [PRI-HIST](../audit/records/PRI-HIST.json).

## PRISM R1–R15 — model compression

| Round | Question | Outcome |
|---|---|---|
| QR1/QR2 | Can full-model low-bit representation preserve task results? | Exact storage control and lossy candidates; locked task and language gates failed. |
| R1 | Are local weight errors direction dependent? | Synthetic/local tile evidence of anisotropy; not a universal law. |
| R2–R3 | Which families, layers and interactions are sensitive? | Embedding/head, Q/K/V/O, MLP and normalization inspected on two models; down projections were especially sensitive in those probes. Single-component restoration did not always help. |
| R4 | Can targeted protection restore capability under the byte cap? | Some development errors fell; zero-regression not shown. |
| R5–R6 | Do selective repairs and same-budget comparisons generalize? | Different best candidates by model; no universally optimal allocation. |
| R7 | Does lower local activation-weighted error predict better output? | Paired comparisons produced counterexamples. |
| R8 | Do combined nonlinear transformations amplify or cancel error? | Local ranking reversals and downstream error amplification; not universal. |
| R9 | Can serialization be made smaller without changing the quantized model? | Exact equality to prior **lossy** candidate; 4.0345× Qwen and 4.0265× Smol actual archive compression. |
| R10–R11 | Can precision redistribution or equivalent transformations help? | Development improvements did not qualify; model-dependent counterexamples. |
| R12–R12D | Is comparison with GGUF technically valid? | A loader shape-handling error was diagnosed and corrected. Frozen R9 compared on 112 MC items and 16 language documents per model; failed strict zero-regression. |
| R13 | How does inherited error contribute downstream? | Clean-state interventions exposed cumulative drift, but oracle states are unavailable at deployment. Cross-term signs alone do not establish cancellation. |
| R14 | Can downstream corrections predict inherited errors? | Synthetic controls found thresholding confounds and some predictability; pretrained diagnostics did not establish zero regression. |
| R15 | Do sensitivity-aligned corrections solve the output problem? | KL improvements could cause teacher-agreement losses or domain NLL regression. No screened candidate passed the strict gate or was packed. Freeze R9. |

The research distinguishes synthetic/local diagnostics, pretrained-model development results and locked qualification. Improved proxy loss is not proof of restored intelligence.

## POTATO ML and PEX4 — low-residency and codec experiments

| Checkpoint | Outcome |
|---|---|
| Earlier GPU research | Historical selective execution substantially reduced allocated GPU memory, with host transfer/cache trade-offs and speed-gate failures. Recovered R12 T4 run passed its historical speed gate: 3.669 decode t/s (prefill excluded), 12.666× allocated VRAM reduction (13,852,897,792 B resident / 1,093,724,672 B candidate), with 16/16 token matches. Complete integrated GPU/CPU deployment not qualified. |
| Windows transport probes | Completed short runs; instability and system-memory deltas, low speeds and failed targets preserved. |
| Split tests | Four dense/MoE exact pack and streaming experiments completed under 768 MiB sampled process RSS. Raw streaming also survived; relaxed llama.cpp was much faster; OLMoE raw logit equality failed. |
| OLMoE R1 | CPU transport improvements increased decode speed; end-to-end prefill and 3 t/s target remained problematic. |
| EA1–EA2 | Adaptive proof-of-concept and integration; EA2 tile validation stopped inference; repair followed. |
| EA3 | Frozen R9 integrated modes matched tested R9 output; low-memory decode near 0.022 t/s was unusably slow. |
| EA4 | Same-host warm resident mode improved speed; 4-thread parity passed; 1-thread hashes failed; cold prefill remained slow. |
| EA5 | Same-host CPU comparisons at several caps plus direct BF16 bit proof and codec benchmark. ZipNN comparison did not complete; 2 GiB exact-packed arm stopped; competitors won throughput at larger caps. |
| EA6 | Targeted profiling/repair recovered 2 GiB exact-packed completion and improved several modes; full repair gate failed. |
| EA7 | Native verification matched frozen R9 decoded words; 2 GiB archive-only mode improved over paired control; low-memory usability gates failed. |
| EA8 | OLMoE constrained cache tests verified greedy parity to raw but not raw logit hashes; packed arithmetic exact on tested outputs; speed gate failed. |
| EA9 | Repeated packed-reference comparisons exact; low-cap cache improved median stress decode 12.3%; higher-cap cache regressed 5.9%. Both gates failed. |

See [benchmarks](BENCHMARKS.md) and [aggregate records](../audit/records/) for public quantitative claims. Code, implementation recipes, calibration details and unpublished experiment payloads are intentionally withheld.
