import random
from typing import List, Tuple

class SpikeTrainGenerator:
    """
    A statistically-plausible fake spike-train generator.

    Attributes:
        num_neurons (int): Number of neurons in the spike train.
        num_samples (int): Total number of samples in the spike train.
        firing_rate (float): Average firing rate of each neuron.
        refractory_period (float): Refractory period for each neuron.
    """

    def __init__(self, num_neurons: int, num_samples: int, firing_rate: float = 10.0, refractory_period: float = 1.0):
        """
        Initialize the SpikeTrainGenerator.

        Args:
            num_neurons (int): Number of neurons in the spike train.
            num_samples (int): Total number of samples in the spike train.
            firing_rate (float, optional): Average firing rate of each neuron. Defaults to 10.0.
            refractory_period (float, optional): Refractory period for each neuron. Defaults to 1.0.
        """
        self.num_neurons = num_neurons
        self.num_samples = num_samples
        self.firing_rate = firing_rate
        self.refractory_period = refractory_period

    def generate(self) -> List[List[float]]:
        """
        Generate a statistically-plausible fake spike-train.

        Returns:
            List[List[float]]: A 2D list where each inner list represents the spike train for a neuron.
        """
        spike_trains = []
        for i in range(self.num_neurons):
            spikes = self._generate_spike_train()
            spike_trains.append(spikes)
        return spike_trains

    def _generate_spike_train(self) -> List[float]:
        """
        Generate a statistically-plausible fake spike-train for a single neuron.

        Returns:
            List[float]: A list of timestamps where the neuron fires.
        """
        spikes = []
        last_fire_time = 0.0
        for i in range(self.num_samples):
            if random.random() < self.firing_rate / 1000 and i - last_fire_time > self.refractory_period:
                spikes.append(i)
                last_fire_time = i
        return spikes


def test_spike_train_generator():
    """
    Test the SpikeTrainGenerator.
    """
    generator = SpikeTrainGenerator(num_neurons=10, num_samples=10000)
    spike_trains = generator.generate()
    for train in spike_trains:
        assert len(train) <= 1000
        assert all(i < j for i, j in zip(train, train[1:]))


if __name__ == "__main__":
    test_spike_train_generator()
