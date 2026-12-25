# Detection, second round

Protocol: docs/detect/PREREG-v2.md. Binoculars; threshold at the 99.5th percentile of the calibration humans of each length; every number from the test half.

## qwen2.5-1.5b: 3 cells with a verdict (first round: 1)

| cell | AUROC (95%) | machine caught | humans flagged | upper bound | verdict | at 99% (secondary) |
|---|---|---|---|---|---|---|
| en short | 0.83 (0.79-0.88) | 12% of 72 | 6 of 750 | 1.6% | refused: AUROC lower bound 0.79, under 0.85 | catches 15%, flags 11 (up to 2.4%) |
| en medium | 0.92 (0.89-0.95) | 14% of 72 | 0 of 750 | 0.4% | refused: the threshold catches 14% of machine texts, under half | catches 33%, flags 3 (up to 1.0%) |
| en long | 0.96 (0.93-0.98) | 61% of 72 | 4 of 750 | 1.2% | given | catches 62%, flags 8 (up to 1.9%) |
| it short | 0.79 (0.73-0.84) | 21% of 71 | 4 of 750 | 1.2% | refused: AUROC lower bound 0.73, under 0.85 | catches 24%, flags 6 (up to 1.6%) |
| it medium | 0.91 (0.86-0.95) | 37% of 73 | 2 of 750 | 0.8% | refused: the threshold catches 37% of machine texts, under half | catches 56%, flags 8 (up to 1.9%) |
| it long | 0.99 (0.98-0.99) | 75% of 72 | 4 of 750 | 1.2% | given | catches 79%, flags 7 (up to 1.7%) |
| es short | 0.87 (0.82-0.91) | 26% of 72 | 9 of 750 | 2.1% | refused: AUROC lower bound 0.82, under 0.85 | catches 28%, flags 12 (up to 2.6%) |
| es medium | 0.95 (0.92-0.97) | 44% of 72 | 8 of 750 | 1.9% | refused: the threshold catches 44% of machine texts, under half | catches 60%, flags 13 (up to 2.7%) |
| es long | 0.99 (0.97-1.00) | 86% of 72 | 8 of 750 | 1.9% | given | catches 86%, flags 11 (up to 2.4%) |

| generator | bucket | n | AUROC | caught |
|---|---|---|---|---|
| gemma3 | short | 71 | 0.90 (0.87-0.92) | 21% |
| qwen3 | short | 72 | 0.88 (0.84-0.92) | 32% |
| sonnet | short | 72 | 0.71 (0.65-0.77) | 7% |
| gemma3 | medium | 73 | 0.95 (0.91-0.97) | 25% |
| qwen3 | medium | 72 | 0.98 (0.96-0.99) | 65% |
| sonnet | medium | 72 | 0.85 (0.81-0.90) | 6% |
| gemma3 | long | 72 | 0.99 (0.99-1.00) | 85% |
| qwen3 | long | 72 | 0.97 (0.94-0.99) | 86% |
| sonnet | long | 72 | 0.96 (0.95-0.98) | 51% |

| second-language writers | n | flagged at 99.5% | upper bound | flagged at 99% |
|---|---|---|---|---|
| human_l2/en/medium | 135 | 0 (0.0%) | 2.2% | 0 (0.0%) |
| human_l2/en/long | 15 | 0 (0.0%) | 18.1% | 0 (0.0%) |
| human_l2/it/short | 407 | 2 (0.5%) | 1.5% | 3 (0.7%) |
| human_l2/it/medium | 364 | 0 (0.0%) | 0.8% | 0 (0.0%) |
| human_l2/it/long | 1 | 0 (0.0%) | 95.0% | 0 (0.0%) |
| human_l2/es/short | 7 | 0 (0.0%) | 34.8% | 0 (0.0%) |
| human_l2/es/medium | 130 | 0 (0.0%) | 2.3% | 0 (0.0%) |
| human_l2/es/long | 13 | 0 (0.0%) | 20.6% | 0 (0.0%) |
| human_l2_corrected/en/medium | 150 | 0 (0.0%) | 2.0% | 0 (0.0%) |
| human_l2_corrected/it/short | 404 | 6 (1.5%) | 2.9% | 12 (3.0%) |
| human_l2_corrected/it/medium | 361 | 3 (0.8%) | 2.1% | 5 (1.4%) |
| human_l2_corrected/it/long | 2 | 0 (0.0%) | 77.6% | 0 (0.0%) |
| human_l2_corrected/es/short | 7 | 0 (0.0%) | 34.8% | 0 (0.0%) |
| human_l2_corrected/es/medium | 132 | 0 (0.0%) | 2.2% | 2 (1.5%) |
| human_l2_corrected/es/long | 11 | 0 (0.0%) | 23.8% | 0 (0.0%) |

| reflip-rewritten | n | AUROC | caught |
|---|---|---|---|
| medium | 18 | 0.59 | 17% |
| long | 26 | 0.61 | 15% |

Ships: yes, more verdicts than the first round.

## qwen2.5-0.5b-q4f16: 2 cells with a verdict (first round: 0)

| cell | AUROC (95%) | machine caught | humans flagged | upper bound | verdict | at 99% (secondary) |
|---|---|---|---|---|---|---|
| en short | 0.72 (0.65-0.78) | 4% of 72 | 3 of 750 | 1.0% | refused: AUROC lower bound 0.65, under 0.85 | catches 6%, flags 5 (up to 1.4%) |
| en medium | 0.85 (0.80-0.89) | 12% of 72 | 2 of 750 | 0.8% | refused: AUROC lower bound 0.80, under 0.85 | catches 17%, flags 6 (up to 1.6%) |
| en long | 0.96 (0.94-0.97) | 32% of 72 | 5 of 750 | 1.4% | refused: the threshold catches 32% of machine texts, under half | catches 40%, flags 6 (up to 1.6%) |
| it short | 0.78 (0.72-0.84) | 8% of 71 | 2 of 750 | 0.8% | refused: AUROC lower bound 0.72, under 0.85 | catches 11%, flags 3 (up to 1.0%) |
| it medium | 0.90 (0.86-0.94) | 47% of 73 | 8 of 750 | 1.9% | refused: the threshold catches 47% of machine texts, under half | catches 56%, flags 16 (up to 3.2%) |
| it long | 0.99 (0.98-0.99) | 65% of 72 | 2 of 750 | 0.8% | given | catches 78%, flags 8 (up to 1.9%) |
| es short | 0.84 (0.80-0.89) | 10% of 72 | 2 of 750 | 0.8% | refused: AUROC lower bound 0.80, under 0.85 | catches 11%, flags 3 (up to 1.0%) |
| es medium | 0.94 (0.92-0.97) | 49% of 72 | 3 of 750 | 1.0% | refused: the threshold catches 49% of machine texts, under half | catches 57%, flags 10 (up to 2.3%) |
| es long | 0.97 (0.94-0.98) | 68% of 72 | 3 of 750 | 1.0% | given | catches 72%, flags 6 (up to 1.6%) |

| generator | bucket | n | AUROC | caught |
|---|---|---|---|---|
| gemma3 | short | 71 | 0.83 (0.78-0.88) | 8% |
| qwen3 | short | 72 | 0.84 (0.78-0.89) | 12% |
| sonnet | short | 72 | 0.66 (0.60-0.71) | 1% |
| gemma3 | medium | 73 | 0.90 (0.85-0.94) | 34% |
| qwen3 | medium | 72 | 0.95 (0.91-0.98) | 67% |
| sonnet | medium | 72 | 0.81 (0.77-0.85) | 7% |
| gemma3 | long | 72 | 0.99 (0.98-0.99) | 69% |
| qwen3 | long | 72 | 0.98 (0.96-0.99) | 81% |
| sonnet | long | 72 | 0.92 (0.89-0.95) | 15% |

| second-language writers | n | flagged at 99.5% | upper bound | flagged at 99% |
|---|---|---|---|---|
| human_l2/en/medium | 135 | 0 (0.0%) | 2.2% | 0 (0.0%) |
| human_l2/en/long | 15 | 0 (0.0%) | 18.1% | 0 (0.0%) |
| human_l2/it/short | 407 | 0 (0.0%) | 0.7% | 1 (0.2%) |
| human_l2/it/medium | 364 | 1 (0.3%) | 1.3% | 1 (0.3%) |
| human_l2/it/long | 1 | 1 (100.0%) | 100.0% | 1 (100.0%) |
| human_l2/es/short | 7 | 0 (0.0%) | 34.8% | 0 (0.0%) |
| human_l2/es/medium | 130 | 0 (0.0%) | 2.3% | 0 (0.0%) |
| human_l2/es/long | 13 | 0 (0.0%) | 20.6% | 0 (0.0%) |
| human_l2_corrected/en/medium | 150 | 0 (0.0%) | 2.0% | 0 (0.0%) |
| human_l2_corrected/it/short | 404 | 4 (1.0%) | 2.3% | 6 (1.5%) |
| human_l2_corrected/it/medium | 361 | 2 (0.6%) | 1.7% | 7 (1.9%) |
| human_l2_corrected/it/long | 2 | 1 (50.0%) | 97.5% | 1 (50.0%) |
| human_l2_corrected/es/short | 7 | 0 (0.0%) | 34.8% | 0 (0.0%) |
| human_l2_corrected/es/medium | 132 | 1 (0.8%) | 3.5% | 4 (3.0%) |
| human_l2_corrected/es/long | 11 | 0 (0.0%) | 23.8% | 0 (0.0%) |

| reflip-rewritten | n | AUROC | caught |
|---|---|---|---|
| medium | 18 | 0.63 | 17% |
| long | 26 | 0.58 | 12% |

Ships: yes, more verdicts than the first round.

