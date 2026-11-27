"""
Module for storing project-wide configuration options.

This module stores the default and allowed values for various parameters used throughout the project.
"""

class Config:
    """
    Configuration class holding all project-wide settings.
    """

    def __init__(self):
        self._config = {
            'num_channels': 10,  # number of channels in the synthetic data
            'sample_rate': 1000.0,  # sampling rate for the synthetic data (Hz)
            'signal_duration': 60.0,  # duration of the synthetic signal (s)
            'spike_train_duration': 30.0,  # duration of the synthetic spike train (s)
            'num_spikes': 100,  # number of spikes in the synthetic spike train
        }

    @property
    def num_channels(self):
        """
        Number of channels in the synthetic data.

        :return: int
        """
        return self._config['num_channels']

    @property
    def sample_rate(self):
        """
        Sampling rate for the synthetic data (Hz).

        :return: float
        """
        return self._config['sample_rate']

    @property
    def signal_duration(self):
        """
        Duration of the synthetic signal (s).

        :return: float
        """
        return self._config['signal_duration']

    @property
    def spike_train_duration(self):
        """
        Duration of the synthetic spike train (s).

        :return: float
        """
        return self._config['spike_train_duration']

    @property
    def num_spikes(self):
        """
        Number of spikes in the synthetic spike train.

        :return: int
        """
        return self._config['num_spikes']

# Create a singleton instance for easy access to config values
_config = Config()

def get_config():
    """
    Get an instance of the configuration class.

    :return: Config
    """
    return _config.copy()  # Return a copy to avoid shared state

if __name__ == '__main__':
    print(get_config().__dict__)
