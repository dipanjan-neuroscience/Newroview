import sys
import os
import asyncio

# Ensure we can import the core engine from the parent directory
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from audiagram_core import build_audiagram

filename = "audiagram_01_eeg_bands.mp3"
concept_name = "Full EEG Frequency Bands"
script = [
    "Sound Key: In this audiagram, the speed of the pulsing sound represents the wave frequency. The volume represents the electrical amplitude. Slow waves are very loud, while fast waves are much quieter.",
    "An EEG recording measures electrical brain activity. Let's listen to how frequency and amplitude change together across the five major bands.",
    "First, Delta waves. These occur in deep sleep. They are large, slow, and rolling. Because many neurons fire together, they have a massive volume.",
    "<sound: eeg_delta>",
    "Next, Theta waves, linked to drowsiness. They are slightly faster and noticeably quieter.",
    "<sound: eeg_theta>",
    "Now, Alpha waves. These appear when you are awake but relaxed. The frequency increases, and the volume drops further.",
    "<sound: eeg_alpha>",
    "Next, Beta waves, occurring during active concentration. They sound like a rapid, low-volume buzz.",
    "<sound: eeg_beta>",
    "Finally, Gamma waves. These represent intense focus. They flutter incredibly fast but are very quiet, representing highly desynchronized, low-amplitude activity.",
    "<sound: eeg_gamma>"
]

if __name__ == "__main__":
    asyncio.run(build_audiagram(filename, concept_name, script))
