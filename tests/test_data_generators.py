"""Smoke tests for data_generators."""
import unittest

from neuroscience_generator import data_generators


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(data_generators, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(data_generators) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
