import unittest
from neuroscience_generator import data_generators

class TestDataGenerators(unittest.TestCase):

    def test_gaussian_signal(self):
        signal = data_generators.gaussian_signal(mean=5, std_dev=2, duration=1000)
        self.assertEqual(len(signal), 1000)

    def test_poisson_spike_train(self):
        spike_train = data_generators.poisson_spike_train(rate=10, duration=1000)
        self.assertEqual(len(spike_train), 1000)
        self.assertGreaterEqual(sum(spike_train), 80) # Average firing rate is 10 spikes per 100 samples

    def test_gaussian_signal_defaults(self):
        signal = data_generators.gaussian_signal()
        self.assertEqual(signal, [1.2246467991473532] * 1000)

    def test_poisson_spike_train_defaults(self):
        spike_train = data_generators.poisson_spike_train()
        self.assertEqual(spike_train, [1 if random.random() < 10/100 else 0] * 1000)

if __name__ == '__main__':
    unittest.main()
