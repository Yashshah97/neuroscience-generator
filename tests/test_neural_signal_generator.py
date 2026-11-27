"""Smoke tests for neural_signal_generator."""
import unittest

from neuroscience_generator import neural_signal_generator


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(neural_signal_generator, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(neural_signal_generator) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
