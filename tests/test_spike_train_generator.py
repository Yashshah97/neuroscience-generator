import unittest
from neuroscience_generator import spike_train_generator

class TestSpikeTrainGenerator(unittest.TestCase):

    def test_init(self):
        generator = spike_train_generator.SpikeTrainGenerator(10, 10000)
        self.assertEqual(generator.num_neurons, 10)
        self.assertEqual(generator.num_samples, 10000)

    def test_generate(self):
        generator = spike_train_generator.SpikeTrainGenerator(10, 10000)
        spike_trains = generator.generate()
        self.assertIsInstance(spike_trains, list)
        self.assertEqual(len(spike_trains), 10)
        for train in spike_trains:
            self.assertIsInstance(train, list)

    def test_generate_spike_train(self):
        generator = spike_train_generator.SpikeTrainGenerator(1, 10000)
        spikes = generator._generate_spike_train()
        self.assertIsInstance(spikes, list)

if __name__ == "__main__":
    unittest.main()
