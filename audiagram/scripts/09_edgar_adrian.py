import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_09_edgar_adrian.mp3"
concept_name = "Edgar Adrian's Rate Coding"
script = [
    "Sound Key: A low background hum represents physical pressure on the skin. The sharp clicks represent the sensory neuron firing. The volume of the clicks is strictly identical at all times.",
    "In 1928, Edgar Adrian discovered the principle of frequency modulation in the nervous system. He proved that our brains do not code a stronger sensation by making individual electrical spikes larger. Instead, the spikes remain the exact same size, but fire much faster.",
    "This is identical to how an FM radio works, translating information entirely into changes in frequency. Let's listen. First, a light weight is placed on the skin.",
    "<sound: adrian_light>",
    "Next, a medium weight is applied. The physical hum gets slightly louder, and the spikes speed up.",
    "<sound: adrian_medium>",
    "Finally, a very heavy weight is applied. The individual spikes remain exactly the same volume, but they fire in a rapid torrent.",
    "<sound: adrian_heavy>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
