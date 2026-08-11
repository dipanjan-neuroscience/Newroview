import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_05_simple_cell.mp3"
concept_name = "Simple Cell Receptive Field"
script = [
    "Sound Key: A continuous tone represents a bar of light. A low pitch represents a horizontal bar, while a high pitch represents a vertical bar. The clicks represent the firing rate of the cell.",
    "Simple cells in the visual cortex are highly sensitive to the orientation of a stimulus. This specific cell prefers completely vertical lines.",
    "First, a horizontal bar of light is presented. The cell does not care, remaining near silence.",
    "<sound: simple_horizontal>",
    "Next, the bar rotates to a diagonal forty-five degree angle. The cell fires moderately.",
    "<sound: simple_diagonal>",
    "Finally, the bar rotates to a perfectly vertical orientation. The cell fires vigorously.",
    "<sound: simple_vertical>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
