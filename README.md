# ForgeMind

**CAD-aware physical intelligence for safer, more explainable engineering.**

ForgeMind is a small, reproducible workbench for connecting the disciplines behind modern engineering AI:

- 3D/CAD context and geometric constraints
- computer vision and sensor fusion
- simulation and sim-to-real experiments
- state estimation and feedback control
- edge inference and latency budgets
- human-readable evidence for every decision

The first vertical slice is deliberately modest: ingest geometric reference data, fuse noisy observations, score an anomaly, and emit an explanation that a human engineer can inspect. The architecture is designed so real CAD kernels, cameras, simulators, and learned models can be added without replacing the decision contract.

## Design principles

1. **Evidence before confidence:** every result carries observations, thresholds, and provenance.
2. **Physics-aware interfaces:** geometry and control constraints are first-class inputs, not post-processing.
3. **Replayable experiments:** deterministic inputs make latency and quality regressions measurable.
4. **Safe by default:** examples target inspection and maintenance workflows, not weapon guidance or harmful automation.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python examples/inspection_demo.py
pytest
```

## Roadmap

- [x] Typed observation, geometry, anomaly, and explanation contracts
- [x] Deterministic sensor-fusion and anomaly-scoring example
- [ ] STEP/OCCT adapter for real B-Rep features
- [ ] Open3D and camera replay adapters
- [ ] Simulation adapter with measurable latency/jitter budgets
- [ ] Optional model-serving adapter for edge inference
- [ ] Web dashboard for replay, evidence, and review decisions

## License

Apache-2.0. See [LICENSE](LICENSE).
