import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_02_synapse.mp3"
concept_name = "Synaptic Transmission"
script = [
    "Sound Key: Spatial movement is represented by panning from your left ear to your right ear. A pure tone is an electrical signal, clicks are vesicles releasing, and white noise is chemical fluid.",
    "A synapse is the microscopic gap between two neurons. When an electrical signal reaches the end of the first neuron, it triggers the release of chemical messengers called neurotransmitters. These chemicals float across the gap and bind to the second neuron, passing the message along.",
    "Let's listen to that journey from the presynaptic cell on your left, across the cleft, to the postsynaptic cell on your right.",
    "<sound: synaptic_transmission>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
