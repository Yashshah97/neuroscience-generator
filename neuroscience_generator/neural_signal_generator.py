import random
import math

class NeuralSignalGenerator:
    """
    A statistically-plausible fake neural signal generator.

    Attributes:
        amplitude (float): The maximum value of the generated signal.
        frequency (float): The frequency of the signal in Hz.
        phase (float): The initial phase of the signal.
        noise_stddev (float): The standard deviation of the additive noise.
    """

    def __init__(self, amplitude=1.0, frequency=10.0, phase=0.0, noise_stddev=0.1):
        """
        Initializes a new NeuralSignalGenerator instance.

        Args:
            amplitude (float, optional): The maximum value of the generated signal. Defaults to 1.0.
            frequency (float, optional): The frequency of the signal in Hz. Defaults to 10.0.
            phase (float, optional): The initial phase of the signal. Defaults to 0.0.
            noise_stddev (float, optional): The standard deviation of the additive noise. Defaults to 0.1.
        """
        self.amplitude = amplitude
        self.frequency = frequency
        self.phase = phase
        self.noise_stddev = noise_stddev

    def generate(self, duration):
        """
        Generates a statistically-plausible fake neural signal.

        Args:
            duration (float): The duration of the generated signal in seconds.

        Returns:
            list: A list of float values representing the generated signal.
        """
        samples = int(duration * self.frequency)
        signal = [self.amplitude * math.sin(2 * math.pi * self.frequency * t + self.phase) for t in range(samples)]
        noise = [random.gauss(0, self.noise_stddev) for _ in range(samples)]
        return [s + n for s, n in zip(signal, noise)]

# Example usage:
generator = NeuralSignalGenerator()
signal = generator.generate(1.0)
print(signal)
