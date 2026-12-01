# Global Energy Grid Simulator

An offline Python simulator for fictional electrical systems. It is intended for electrical engineering students and educators, researchers running reproducible experiments, and planners comparing hypothetical energy scenarios.

The initial version advances a deterministic virtual clock and balances available generation against requested demand at a single bus. It reports energy served, curtailed, and unserved for each interval.

## Run locally

From the repository root, use Python 3.11 or newer. The example and tests run directly from the checkout using only the Python standard library.

```sh
python3 -m global_energy_grid_simulator
python3 -m unittest discover -s tests -v
```

The example covers three fictional 30-minute intervals. The first meets demand exactly, the second curtails 2 MWh, and the third leaves 2 MWh of demand unserved.

## Project direction

The long-term goal is a laboratory for studying power flow, renewable generation, storage, dispatch, markets, and capacity planning across interconnected fictional regions. The main engineering challenge is preserving physical consistency, numerical accuracy, and reproducibility as those models run at different time scales.

See the [scientific scope and roadmap](docs/scientific-scope-and-roadmap.md) for assumptions, validation cases, and future work. The project uses entirely synthetic data and conventional engineering methods, runs locally, and excludes real infrastructure integrations, AI/ML, and proprietary reuse.

Licensed under the [MIT License](LICENSE).
