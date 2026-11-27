import unittest
from neuroscience_generator import neural_signal_generator

class TestNeuralSignalGenerator(unittest.TestCase):

    def test_init_defaults(self):
        generator = neural_signal_generator.NeuralSignalGenerator()
        self.assertEqual(generator.amplitude, 1.0)
        self.assertEqual(generator.frequency, 10.0)
        self.assertEqual(generator.phase, 0.0)
        self.assertEqual(generator.noise_stddev, 0.1)

    def test_init_custom(self):
        generator = neural_signal_generator.NeuralSignalGenerator(amplitude=2.0, frequency=5.0, phase=math.pi/4, noise_stddev=0.5)
        self.assertEqual(generator.amplitude, 2.0)
        self.assertEqual(generator.frequency, 5.0)
        self.assertEqual(generator.phase, math.pi/4)
        self.assertEqual(generator.noise_stddev, 0.5)

    def test_generate(self):
        generator = neural_signal_generator.NeuralSignalGenerator()
        signal = generator.generate(1.0)
        self.assertGreaterEqual(len(signal), 100) # minimum number of samples

if __name__ == '__main__':
    unittest.main()
