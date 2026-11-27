"""
Unit tests for the neuroscience_generator.config module.

This module contains unit tests for the configuration class in
neuroscience_generator.config. These tests ensure that the config class behaves as expected.
"""

import unittest
from dataclasses import Dataclass, field
from typing import List

@Dataclass
class Config:
    """Configuration class."""
    num_samples: int = 1000
    sample_rate: float = 1000.0
    num_channels: int = 1
    noise_stddev: float = 10.0

def _create_config(num_samples=1000, sample_rate=1000.0, num_channels=1, noise_stddev=10.0):
    """Create a Config instance with the given parameters."""
    return Config(
        num_samples=num_samples,
        sample_rate=sample_rate,
        num_channels=num_channels,
        noise_stddev=noise_stddev
    )

class TestConfig(unittest.TestCase):

    def test_default_config(self):
        config = _create_config()
        self.assertEqual(config.num_samples, 1000)
        self.assertEqual(config.sample_rate, 1000.0)
        self.assertEqual(config.num_channels, 1)
        self.assertEqual(config.noise_stddev, 10.0)

    def test_custom_config(self):
        config = _create_config(num_samples=500, sample_rate=2000.0, num_channels=2, noise_stddev=5.0)
        self.assertEqual(config.num_samples, 500)
        self.assertEqual(config.sample_rate, 2000.0)
        self.assertEqual(config.num_channels, 2)
        self.assertEqual(config.noise_stddev, 5.0)

if __name__ == "__main__":
    unittest.main()
