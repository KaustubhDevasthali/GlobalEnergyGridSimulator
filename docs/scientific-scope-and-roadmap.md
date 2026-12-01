# Scientific Scope and Roadmap

## Current model

The model aggregates available generation and requested demand at one fictional, lossless electrical bus. Both inputs are finite nonnegative active power values in MW and are constant within each interval. Generation can be reduced freely to serve demand. Each scenario starts at minute zero, and a fixed positive integer number of minutes defines each successive half-open interval `[start, end)`.

For a step of `step_minutes`, convert each power input to energy in MWh using `E = P × (step_minutes / 60)`. Served energy is the smaller of available and requested energy. Curtailment is unused available energy, and unserved energy is unmet demand. The model preserves two accounting identities up to floating-point rounding:

```text
available generation = served + curtailed
requested demand     = served + unserved
```

In this lossless model, generated energy equals served energy. Curtailment and unserved demand are accounting quantities. The model treats intervals independently and omits network flows, voltage, frequency, storage, and ramping. Identical ordered inputs and step lengths repeat the same results. Tests check analytical cases for a balanced bus, surplus, shortage, and idle intervals, along with time progression and energy conservation.

## Planned phases

| Phase | Components | Validation target |
| --- | --- | --- |
| 1. Synthetic operations | Add generation and demand profiles, synthetic weather, ordinary maintenance schedules, and storage state. | Reproduce fixed synthetic profiles and verify battery energy conservation, efficiency, and charge bounds. |
| 2. Electrical networks | Add buses, lines, and transformers. Introduce DC power flow, then steady-state AC power flow. | Match analytical and synthetic reference cases, report residuals, and distinguish solver failure from operating-limit violations. |
| 3. Dispatch and markets | Coordinate generation, demand, storage, and network limits through conventional mathematical optimization. Add pricing and regional exchanges. | Compare small cases with hand-computed optima and verify feasibility and synthetic settlement accounting. |
| 4. Experiments and planning | Add local checkpoints, replay, branching, scenario comparisons, and long-term generation and network investment studies. | Reproduce resumed runs and verify planning results against small reference scenarios. |
| 5. Visualization and scale | Connect geographic and single-line views, time controls, and local exports to simulation results. Measure performance on larger fictional networks. | Check displayed and exported values against computed results and record runtime and numerical error on synthetic cases. |

The kernel coordinates time and state. Physical and optimization models calculate results from explicit inputs, and persistence and visualization consume those results. Each fidelity level should document its assumptions, units, and numerical tolerances.

All phases run locally on synthetic data for civilian education, engineering, and planning. The project excludes real grid topology and operating records, controller or SCADA connectivity, infrastructure security or attack modeling, cloud dependencies, AI/ML, and proprietary implementations. Public electrical engineering equations and non-sensitive scientific references are in scope.
