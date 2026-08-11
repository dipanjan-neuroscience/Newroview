import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_04_receptive_fields.mp3"
concept_name = "On-Center Receptive Fields"
script = [
    "Sound Key: The firing rate of the neuron is represented by the speed of the clicking. Dead silence means the neuron is being actively inhibited.",
    "An On-Center Ganglion cell in the retina fires rapidly when light hits its center, but is inhibited when light hits its outer ring. First, listen to the baseline firing rate in the dark.",
    "<sound: receptive_baseline>",
    "Now, a spotlight hits the exact center of the receptive field, causing vigorous firing.",
    "<sound: receptive_center>",
    "Next, the light moves strictly to the surround ring, causing complete inhibition, followed by a brief rebound burst when the light turns off.",
    "<sound: receptive_surround>",
    "Finally, diffuse light covers both the center and the surround at the same time. The excitation and inhibition cancel out, returning the cell to a weak baseline firing rate.",
    "<sound: receptive_diffuse>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
