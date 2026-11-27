# Neuroscience Synthetic Data Generator

This open-source tool generates realistic neural signal and spike-train data, allowing researchers to test and validate their algorithms without relying on real-world datasets. With its focus on statistical plausibility and ease of use, this synthetic data generator is an essential resource for the neuroscience community. By leveraging pure Python code, users can easily integrate and customize the tool to suit their specific needs.

## What makes it unique

Combines neural signal and spike-train data with a statistically-plausible fake data generator for testing — a niche where few ready-made tools exist.

## Features

- **`neuroscience_generator/config.py`** — Module for storing project-wide configuration options
- **`neuroscience_generator/data_generators.py`** — Module containing functions to generate synthetic data
- **`neuroscience_generator/neural_signal_generator.py`** — Module implementing a statistically-plausible fake neural signal generator
- **`neuroscience_generator/spike_train_generator.py`** — Module implementing a statistically-plausible fake spike-train generator
- **`neuroscience_generator/tests_test_config.py`** — Unit tests for the config module
- **`neuroscience_generator/core.py`** — main domain logic and public entry points

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/neuroscience-generator.git
cd neuroscience-generator

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
neuroscience-generator/
├── neuroscience_generator/
│   ├── config.py
│   ├── data_generators.py
│   ├── neural_signal_generator.py
│   ├── spike_train_generator.py
│   ├── tests_test_config.py
│   ├── core.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **neuroscience** · Archetype: **generator** ·
Built autonomously by JARVIS on 2026-11-27. MIT licensed.
