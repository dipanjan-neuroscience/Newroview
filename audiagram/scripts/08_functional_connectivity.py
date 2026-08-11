import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_08_functional_connectivity.mp3"
concept_name = "Functional Connectivity"
script = [
    "Sound Key: The volume of the sound represents the BOLD signal, or blood flow, measured by an fMRI. We will listen to three distinct brain regions one after the other. Pay close attention to the rhythm of their volume swells.",
    "In brain networks, regions that are functionally connected will have synchronized blood flow over time, even while you are completely at rest. Regions that are not part of the network fluctuate independently.",
    "First, let's listen to Region 1, located in your left ear. Notice its slow, rhythmic volume swells.",
    "<sound: bold_region1>",
    "Next, let's listen to Region 2, located in your right ear. Notice that its volume swells follow the exact same rhythm and timing as Region 1, proving they are functionally connected.",
    "<sound: bold_region2>",
    "Finally, let's listen to Region 3, located in the center. Notice its volume rises and falls at completely different, random times. It is completely out of sync, proving it is not connected to the network.",
    "<sound: bold_region3>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
