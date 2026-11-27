"""
Module containing functions to generate synthetic neural signal and spike-train data.

This module provides pure-Python implementations of statistical models for generating
synthetic neural signal and spike-train data. These models are designed to be used in
testing and simulation scenarios where realistic but fake data is required.
"""

import random

def gaussian_signal(mean=0, std_dev=1, duration=1000, sampling_rate=100):
    """
    Generate a synthetic Gaussian signal.

    Args:
        mean (float): Mean of the Gaussian distribution. Defaults to 0.
        std_dev (float): Standard deviation of the Gaussian distribution. Defaults to 1.
        duration (int): Duration of the signal in samples. Defaults to 1000.
        sampling_rate (int): Sampling rate of the signal. Defaults to 100.

    Returns:
        list: Synthetic Gaussian signal values.
    """
    return [mean + std_dev * random.gauss(0, 1) for _ in range(duration)]

def poisson_spike_train(rate=10, duration=1000):
    """
    Generate a synthetic Poisson spike train.

    Args:
        rate (float): Average firing rate of the neuron. Defaults to 10.
        duration (int): Duration of the spike train in samples. Defaults to 1000.

    Returns:
        list: Synthetic Poisson spike train spikes (1 for spike, 0 otherwise).
    """
    return [1 if random.random() < rate / 100 else 0 for _ in range(duration)]
