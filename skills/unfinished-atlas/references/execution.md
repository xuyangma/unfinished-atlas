# Experiment execution and evaluation safeguards

Apply these controls in Route E whenever driving compute for training, ablations, or evaluations, and check them in Route C when auditing empirical claims. Record receipts on disk rather than relying on memory.

## Execution and comparison controls

1. **Reproducibility and paired controls.** Pin base or pretrained artifacts and shared initializations with SHA-256 checksums. Lock data splits with zero leakage. Compare variants on a shared random and sampling stream, reporting per-seed results and paired confidence intervals rather than single-seed snapshots.
2. **Data-quality floor.** Never relax cleaning thresholds, loosen filtering criteria, or duplicate examples to reach a target sample count. Report actual valid pool size honestly and adjust budgets accordingly.
3. **Budget tiering and staged execution.** Use small fixed-budget runs for fast elimination during exploration. For large or overnight runs, stage verified data pools, frozen configs, and launch scripts without auto-launching until explicitly authorized. Log compute time and peak memory.
4. **Raw vs. deterministic post-processing isolation.** Whenever deterministic projection, clipping, filtering, or heuristic post-processing is applied, report raw and post-processed outputs side-by-side with per-sample rescued and degraded counts plus edit magnitudes. Never attribute post-processing gains to model training.
5. **Single-use held-out test discipline.** Once a held-out test set is inspected for tuning, diagnosis, or model selection, immediately downgrade it to a non-independent development or diagnostic set and do not reuse it as an independent final test.
6. **Milestone write-back.** After milestone runs in a tracked project, prompt (or confirm) to append concise structured evidence, execution deviations, and forecast revisits so conclusions persist across sessions.

## General evaluation audits

7. **Sample-size-matched diversity (Equal-N).** When comparing diversity or spread across passing outputs, resample passing sets to the shared minimum valid count (`min-N`) so higher pass-rate models do not artificially inflate diversity.
8. **Conditional controllability 2×2 check.** When evaluating conditional generation or interventions, check both matched-condition validity gains and swapped-condition spillover reductions to rule out trivial abstention or refusal artifacts.
9. **Constraint consistency and uncurated qualitative audits.** Verify domain constraints, normalization bounds, and unit or coordinate transforms match the evaluator before running. Pair qualitative or visual galleries with improved cases, degraded or failure cases, and a fixed-seed uncurated random sample to prevent cherry-picking.

Minimum receipt fields: artifact and initialization SHA-256 hashes, actual valid pool size, raw vs. post-processed table, test-set independence status, and compute/memory ledger.
