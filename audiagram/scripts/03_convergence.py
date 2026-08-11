import sys
import os
import asyncio

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_03_convergence.mp3"
concept_name = "Neural Convergence"
script = [
    "Sound Key: Spatial location is mapped across your left and right ears. Distinct pitches represent different incoming dendrites. The loud center tone represents the single cell body reaching its threshold.",
    "Think of neural convergence like many distinct streams flowing into a single river. Scattered signals from multiple locations merge into one cell to trigger a massive response. Listen to the scattered inputs sum together.",
    "<sound: neural_convergence>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
