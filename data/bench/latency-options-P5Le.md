P5Le: COMPLETE. Times are median / p95 in ms; partial rows are labeled.

| Option (status; n) | Total | Embed | Retrieval | Rerank | Overlap@5 | Overlap@10 | Spearman@10 (n) | Hit@5 / @10 (n) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B-cpu-50 (COMPLETE; 438) | 2255.965 / 2737.972 | 39.726 / 54.250 | 16.418 / 20.818 | 2193.707 / 2680.129 | 1.000 | 1.000 | 1.000 (437) | 0.916 / 0.938 (438) |
| A-mps-50 (COMPLETE; 438) | 1264.992 / 1720.021 | 38.581 / 56.948 | 17.824 / 21.164 | 1203.203 / 1650.598 | 1.000 | 0.999 | 1.000 (437) | 0.916 / 0.938 (438) |
| B-cpu-25 (COMPLETE; 438) | 1145.298 / 1381.870 | 35.158 / 55.412 | 18.450 / 21.008 | 1080.668 / 1308.797 | 0.841 | 0.798 | 0.999 (435) | 0.900 / 0.916 (438) |
| B-cpu-12 (COMPLETE; 438) | 545.393 / 637.868 | 35.030 / 51.982 | 18.229 / 20.748 | 483.573 / 579.343 | 0.649 | 0.582 | 0.999 (421) | 0.868 / 0.879 (438) |
| B-cpu-10 (COMPLETE; 438) | 454.790 / 524.450 | 34.960 / 51.872 | 18.218 / 20.617 | 394.514 / 465.457 | 0.607 | 0.531 | 0.999 (418) | 0.858 / 0.868 (438) |
| C-fused (COMPLETE; 438) | 50.562 / 67.638 | 37.220 / 53.579 | 13.219 / 14.710 | 0.000 / 0.000 | 0.438 | 0.457 | 0.455 (384) | 0.815 / 0.868 (438) |
| D-mps-10 (COMPLETE; 438) | 213.837 / 243.100 | 38.185 / 53.769 | 18.420 / 20.815 | 152.123 / 177.401 | 0.607 | 0.532 | 0.999 (418) | 0.858 / 0.868 (438) |

Overlap uses min(k, CPU reference length); Spearman uses shared chunks only.
Hit rates use frozen expected parent IDs; all quality values are macro means over recorded queries.
COMPLETE describes measurement coverage, not speed/quality acceptance. See the JSON for reasons and raw samples.
