# flow-metric-collector

> Lightweight Python CLI utility (dd4e63) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/niklas-brandt/flow-metric-collector.git
cd flow-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "charlie| amber| prism"
metric-collector --verbose
```

## Highlights

- Build `0.4.1` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 niklas-brandt.
