# Architecture Plan

- `neuroscience_generator/config.py` — Module for storing project-wide configuration options
- `neuroscience_generator/data_generators.py` — Module containing functions to generate synthetic data
- `neuroscience_generator/neural_signal_generator.py` — Module implementing a statistically-plausible fake neural signal generator
- `neuroscience_generator/spike_train_generator.py` — Module implementing a statistically-plausible fake spike-train generator
- `neuroscience_generator/tests_test_config.py` — Unit tests for the config module
- `neuroscience_generator/core.py` — main domain logic and public entry points
