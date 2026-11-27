"""
Neural signal and spike-train data generator.

This module contains the core functionality of the synthetic data generator.
"""

import random
from typing import List, Tuple

def generate_neural_signal(
    num_samples: int,
    sample_rate: float,
    amplitude: float,
    frequency: float,
) -> List[float]:
    """
    Generate a neural signal as a list of floats.

    Args:
        num_samples (int): Number of samples to generate.
        sample_rate (float): Sampling rate in Hz.
        amplitude (float): Amplitude of the signal.
        frequency (float): Frequency of the signal in Hz.

    Returns:
        List[float]: A list of floats representing the neural signal.
    """
    return [
        amplitude * math.sin(2 * math.pi * frequency * i / sample_rate)
        for i in range(num_samples)
    ]

def generate_spike_train(
    num_spikes: int,
    spike_interval_mean: float,
    spike_interval_stddev: float,
) -> List[float]:
    """
    Generate a spike train as a list of floats.

    Args:
        num_spikes (int): Number of spikes to generate.
        spike_interval_mean (float): Mean interval between spikes in seconds.
        spike_interval_stddev (float): Standard deviation of the interval between spikes.

    Returns:
        List[float]: A list of floats representing the spike train, where each float is a spike time in seconds.
    """
    return [
        random.gauss(spike_interval_mean, spike_interval_stddev)
        for _ in range(num_spikes)
    ]

def generate_data(
    num_signals: int,
    signal_params: List[Tuple[float, float]],
) -> Tuple[List[List[float]], List[List[float]]]:
    """
    Generate multiple neural signals and spike trains.

    Args:
        num_signals (int): Number of signals to generate.
        signal_params (List[Tuple[float, float]]): List of tuples containing the parameters for each signal,
            where each tuple contains the sampling rate, amplitude, and frequency.

    Returns:
        Tuple[List[List[float]], List[List[float]]]: A tuple containing two lists of lists of floats: the first
            list is a list of neural signals, and the second list is a list of spike trains.
    """
    signals = []
    spike_trains = []
    for _ in range(num_signals):
        signal_params_list = random.sample(signal_params, 1)[0]
        signals.append(generate_neural_signal(*signal_params_list))
        spike_train_params = {
            'num_spikes': random.randint(10, 100),
            'spike_interval_mean': random.uniform(0.01, 0.1),
            'spike_interval_stddev': random.uniform(0.001, 0.01),
        }
        spike_trains.append(generate_spike_train(**spike_train_params))
    return signals, spike_trains
