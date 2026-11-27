"""Demo for Neuroscience Synthetic Data Generator."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import neuroscience_generator

print("Neuroscience Synthetic Data Generator", "v" + neuroscience_generator.__version__)
print("modules:", [m for m in dir(neuroscience_generator) if not m.startswith('_')])
