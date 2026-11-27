import unittest
from neuroscience_generator import tests_test_config

class TestTestConfig(unittest.TestCase):

    def test_create_config(self):
        config = tests_test_config._create_config()
        self.assertIsInstance(config, tests_test_config.Config)

if __name__ == "__main__":
    unittest.main()
