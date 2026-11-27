import unittest
from neuroscience_generator import config

class TestConfig(unittest.TestCase):
    def test_get_config(self):
        config_instance = config.get_config()
        self.assertIsInstance(config_instance, dict)
        self.assertEqual(len(config_instance), 5)

    def test_config_values(self):
        config_instance = config.get_config()
        self.assertEqual(config_instance['num_channels'], 10)
        self.assertAlmostEqual(config_instance['sample_rate'], 1000.0)
        self.assertAlmostEqual(config_instance['signal_duration'], 60.0)
        self.assertAlmostEqual(config_instance['spike_train_duration'], 30.0)
        self.assertEqual(config_instance['num_spikes'], 100)

if __name__ == '__main__':
    unittest.main()
