import unittest
from neuroscience_generator import core
import math
import random
import typing

class TestCore(unittest.TestCase):
    def test_generate_neural_signal(self):
        signal = core.generate_neural_signal(10, 1000, 1, 10)
        self.assertEqual(len(signal), 10)

    def test_generate_spike_train(self):
        spike_train = core.generate_spike_train(5, 0.05, 0.005)
        self.assertEqual(len(spike_train), 5)

    def test_generate_data(self):
        signal_params = [(1000, 1, 10), (2000, 2, 20)]
        signals, spike_trains = core.generate_data(2, signal_params)
        self.assertEqual(len(signals), 2)
        self.assertEqual(len(spike_trains), 2)

    def test_generate_neural_signal_type(self):
        with self.assertRaises(TypeError):
            core.generate_neural_signal('a', 'b', 'c', 'd')

if __name__ == '__main__':
    unittest.main()
