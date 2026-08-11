import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_07_ion_channels.mp3"
concept_name = "Sodium and Potassium Channels"
script = [
    "Sound Key: The opening of Sodium channels is represented by a sharp, fast, high-pitched tone in your left ear. The opening of Potassium channels is represented by a smooth, deep, delayed tone in your right ear.",
    "During an action potential, different ion channels open at different speeds. Sodium channels snap open instantly to depolarize the cell, but they close very quickly. Potassium channels are sluggish—they open slowly to repolarize the cell, and stay open longer.",
    "Listen to a single action potential, paying attention to the fast Sodium in the left, and the slow Potassium in the right.",
    "<sound: ion_ap>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
