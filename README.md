# Neural Network-Based Adaptive Sampling Control
**Albara Khaled Rashed · Individual MATLAB project · Automatic Control Laboratory**

Can a logger reconstruct temperature more accurately by changing when it samples, without taking more readings?

Both schedules take 324 readings in one simulated hour. Uniform sampling alternates between 11- and 12-second gaps according to floor(3600j/324), starting at j = 0. Each schedule holds its last observation until the next reading.

![Error reductions by case](comparison.png)

| Synthetic signal | Metric (°C) | Uniform | Neural | Neural error reduction |
|---|---|---:|---:|---:|
| Familiar demo (2) | MAE | 0.027784 | 0.023353 | 15.95% |
| Familiar demo (2) | RMSE | 0.070201 | 0.057998 | 17.38% |
| Mean of cases 7–16 | MAE | 0.033619 | 0.034393 | −2.30% |
| Mean of cases 7–16 | RMSE | 0.076291 | 0.076817 | −0.69% |

The network improved RMSE in 4 of 10 additional cases and MAE in 2. Timing helped on some signals, but the demo advantage did not carry over on average. No field performance or energy savings were measured.

## Reproduce the comparison
With Python 3.11 or newer, run:

    python -m pip install -r requirements.txt
    python -m unittest -v
    python analyze.py

The script rebuilds the chart and compares arithmetic means of per-case errors, excluding the demo. Positive reduction means lower neural error. The MATLAB utility evaluate.m separately scores any zero-based sampling schedule against a one-second reference.

## Data provenance and limits
cases.csv transcribes rounded results from the author's Automatic Control Laboratory report. The additional-case table had inconsistent middle headings. The order used here (uniform MAE, uniform RMSE, neural MAE, neural RMSE) matches the reported means, case 7 discussion and win counts. Values are reported measurements from simulation, not an independent rerun.

This release reproduces the analysis of reported errors only. The controller, training procedure and original trajectories are omitted. The small synthetic set does not establish superiority on unseen weather data.
