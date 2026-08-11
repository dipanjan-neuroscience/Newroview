import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_06_ltp.mp3"
concept_name = "Long-Term Potentiation"
script = [
    "Sound Key: The firing of the presynaptic cell, Neuron A, is a sharp snap in your left ear. The response of the postsynaptic cell, Neuron B, is a tone in your right ear. The volume of an action potential never changes.",
    "Long-Term Potentiation is the cellular basis of memory. When neurons fire together, their chemical bridge strengthens, making it much easier to communicate.",
    "First, let's listen to the connection before learning. Neuron A fires, but the bridge is weak. Neuron B only produces a quiet, muffled, sub-threshold murmur. It fails to fire an action potential.",
    "<sound: ltp_baseline>",
    "Now, a intense high-frequency stimulation occurs. Both cells are forced to fire rapidly together, strengthening the bridge.",
    "<sound: ltp_tetanus>",
    "Let's listen to the connection after learning. The size of individual action potentials has not changed. However, the bridge is now so efficient that when Neuron A fires a single time, Neuron B instantly and reliably fires a crisp, full-strength action potential of its own.",
    "<sound: ltp_potentiated>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
