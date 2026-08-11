import asyncio
import edge_tts
from pydub import AudioSegment
from pydub.generators import Sine, Square, WhiteNoise
import tempfile
import os
import random
import math

# ------------------------------------------------------------
# Sound Generators
# ------------------------------------------------------------

def generate_eeg(band_name, duration_ms=3500):
    bands = {
        "delta": {"tone": Sine(60),   "pulse_ms": 500, "gain": -2},
        "theta": {"tone": Sine(100),  "pulse_ms": 166, "gain": -6},
        "alpha": {"tone": Sine(200),  "pulse_ms": 100, "gain": -11},
        "beta":  {"tone": Square(300), "pulse_ms": 50,  "gain": -16},
        "gamma": {"tone": Square(400), "pulse_ms": 25,  "gain": -22}
    }
    config = bands[band_name]
    base_tone = config["tone"].to_audio_segment(duration=duration_ms) + config["gain"]
    pulse_length = config["pulse_ms"]
    num_pulses = duration_ms // pulse_length
    pulsed_audio = AudioSegment.silent(duration=0)
    
    for i in range(num_pulses):
        pulse = base_tone[i*pulse_length : (i+1)*pulse_length].fade_in(pulse_length//3).fade_out(pulse_length//3)
        pulsed_audio += pulse
    return pulsed_audio

def generate_synaptic_transmission():
    canvas = AudioSegment.silent(duration=4500)
    ap = Sine(800).to_audio_segment(duration=200).fade_in(50).fade_out(50) - 5
    canvas = canvas.overlay(ap.pan(-0.9), position=200)
    for i in range(5):
        pop = Square(1200).to_audio_segment(duration=15).fade_in(2).fade_out(5) - 8
        canvas = canvas.overlay(pop.pan(-0.6), position=400 + (i * 120))
    
    diffusion = WhiteNoise().to_audio_segment(duration=1500).fade_in(300).fade_out(300) - 20
    swept_diffusion = AudioSegment.silent(duration=0)
    for i in range(30):
        swept_diffusion += diffusion[i*50:(i+1)*50].pan(-0.5 + (i/30 * 1.0))
    canvas = canvas.overlay(swept_diffusion, position=1000)
    
    binding = Sine(600).to_audio_segment(duration=600).fade_in(100).fade_out(200) - 5
    canvas = canvas.overlay(binding.pan(0.8), position=2400)
    return canvas

def generate_neural_convergence():
    canvas = AudioSegment.silent(duration=3500)
    times = [100, 350, 500, 650, 800]
    pans = [-1.0, 0.8, -0.5, 0.4, 0.0]
    pitches = [300, 320, 280, 350, 310]
    for i in range(5):
        signal = Sine(pitches[i]).to_audio_segment(duration=150).fade_in(20).fade_out(50) - 10
        canvas = canvas.overlay(signal.pan(pans[i]), position=times[i])
    threshold = Square(150).to_audio_segment(duration=300).fade_in(50).fade_out(100) - 5
    canvas = canvas.overlay(threshold.pan(0), position=1000)
    spike = Sine(1200).to_audio_segment(duration=200).fade_in(20).fade_out(100) - 2
    canvas = canvas.overlay(spike.pan(0), position=1250)
    return canvas

def generate_receptive_field(state):
    canvas = AudioSegment.silent(duration=3000)
    click = Square(1500).to_audio_segment(duration=10).fade_in(2).fade_out(5) - 5
    
    if state == "baseline":
        for i in range(12):
            pos = i * 250 + random.randint(-50, 50)
            canvas = canvas.overlay(click, position=max(0, pos))
    elif state == "center":
        for i in range(120):
            canvas = canvas.overlay(click, position=i*25)
    elif state == "surround":
        for i in range(25):
            canvas = canvas.overlay(click, position=2200 + (i*20))
    elif state == "diffuse":
        for i in range(18):
            pos = i * 166 + random.randint(-30, 30)
            canvas = canvas.overlay(click, position=max(0, pos))
    return canvas

def generate_simple_cell(state):
    canvas = AudioSegment.silent(duration=3000)
    click = Square(1500).to_audio_segment(duration=10).fade_in(2).fade_out(5) - 5
    
    if state == "horizontal":
        bg = Sine(200).to_audio_segment(duration=2000).fade_in(200).fade_out(200) - 15
        canvas = canvas.overlay(bg, position=500)
        for i in range(4):
            canvas = canvas.overlay(click, position=500 + i*500)
    elif state == "diagonal":
        bg = Sine(400).to_audio_segment(duration=2000).fade_in(200).fade_out(200) - 15
        canvas = canvas.overlay(bg, position=500)
        for i in range(30):
            canvas = canvas.overlay(click, position=500 + i*66)
    elif state == "vertical":
        bg = Sine(800).to_audio_segment(duration=2000).fade_in(200).fade_out(200) - 15
        canvas = canvas.overlay(bg, position=500)
        for i in range(80):
            canvas = canvas.overlay(click, position=500 + i*25)
    return canvas

def generate_ltp(state):
    canvas = AudioSegment.silent(duration=3000)
    neuron_a = Square(800).to_audio_segment(duration=30).fade_in(3).fade_out(7) - 6
    neuron_a = neuron_a.pan(-0.9)
    
    if state == "baseline":
        sub_threshold = Sine(120).to_audio_segment(duration=120).fade_in(30).fade_out(60) - 24
        sub_threshold = sub_threshold.pan(0.9)
        for i in range(3):
            canvas = canvas.overlay(neuron_a, position=i*1000 + 200)
            canvas = canvas.overlay(sub_threshold, position=i*1000 + 240) 
            
    elif state == "tetanus":
        neuron_b_spike = Square(800).to_audio_segment(duration=30).fade_in(3).fade_out(7) - 6
        neuron_b_spike = neuron_b_spike.pan(0.9)
        for i in range(40):
            canvas = canvas.overlay(neuron_a, position=500 + i*50)
            canvas = canvas.overlay(neuron_b_spike, position=500 + i*50 + 8)
            
    elif state == "potentiated":
        neuron_b_spike = Square(800).to_audio_segment(duration=30).fade_in(3).fade_out(7) - 6
        neuron_b_spike = neuron_b_spike.pan(0.9)
        for i in range(3):
            canvas = canvas.overlay(neuron_a, position=i*1000 + 200)
            canvas = canvas.overlay(neuron_b_spike, position=i*1000 + 215) 
            
    return canvas

def generate_ion_ap():
    canvas = AudioSegment.silent(duration=2000)
    stim = Square(150).to_audio_segment(duration=100).fade_in(10).fade_out(20) - 12
    canvas = canvas.overlay(stim, position=200)
    
    na_chan = Square(1200).to_audio_segment(duration=200).fade_in(10).fade_out(50) - 8
    canvas = canvas.overlay(na_chan.pan(-0.9), position=250)
    
    k_chan = Sine(300).to_audio_segment(duration=500).fade_in(150).fade_out(200) - 6
    canvas = canvas.overlay(k_chan.pan(0.9), position=400)
    return canvas

def generate_bold_sequential(region_id):
    duration_ms = 4000
    base_tones = {"region1": Sine(400), "region2": Sine(600), "region3": Sine(250)}
    pans = {"region1": -0.9, "region2": 0.9, "region3": 0.0}
    
    base = base_tones[region_id].to_audio_segment(duration=duration_ms)
    pan_val = pans[region_id]
    
    canvas = AudioSegment.silent(duration=duration_ms)
    chunk_ms = 50
    
    for i in range(duration_ms // chunk_ms):
        t_sec = (i * chunk_ms) / 1000.0
        
        if region_id in ["region1", "region2"]:
            env = -12 + 10 * math.sin(2 * math.pi * 0.5 * t_sec)
        else:
            env = -12 + 10 * math.sin(2 * math.pi * 1.3 * t_sec)
            
        chunk = base[i*chunk_ms : (i+1)*chunk_ms] - abs(env)
        canvas = canvas.overlay(chunk.pan(pan_val), position=i*chunk_ms)
        
    return canvas

def generate_adrian(intensity):
    canvas = AudioSegment.silent(duration=3000)
    click = Square(1500).to_audio_segment(duration=15).fade_in(2).fade_out(5) - 5
    
    if intensity == "light":
        bg = Sine(100).to_audio_segment(duration=2500).fade_in(200).fade_out(200) - 20
        canvas = canvas.overlay(bg, position=250)
        for i in range(10):
            canvas = canvas.overlay(click, position=500 + i*200)
    elif intensity == "medium":
        bg = Sine(100).to_audio_segment(duration=2500).fade_in(200).fade_out(200) - 15
        canvas = canvas.overlay(bg, position=250)
        for i in range(30):
            canvas = canvas.overlay(click, position=500 + i*66)
    elif intensity == "heavy":
        bg = Sine(100).to_audio_segment(duration=2500).fade_in(200).fade_out(200) - 10
        canvas = canvas.overlay(bg, position=250)
        for i in range(80):
            canvas = canvas.overlay(click, position=500 + i*25)
    return canvas

def route_sound(sound_id):
    if sound_id.startswith("eeg_"):
        return generate_eeg(sound_id.split("_")[1])
    elif sound_id == "synaptic_transmission":
        return generate_synaptic_transmission()
    elif sound_id == "neural_convergence":
        return generate_neural_convergence()
    elif sound_id.startswith("receptive_"):
        return generate_receptive_field(sound_id.split("_")[1])
    elif sound_id.startswith("simple_"):
        return generate_simple_cell(sound_id.split("_")[1])
    elif sound_id.startswith("ltp_"):
        return generate_ltp(sound_id.split("_")[1])
    elif sound_id == "ion_ap":
        return generate_ion_ap()
    elif sound_id.startswith("bold_"):
        return generate_bold_sequential(sound_id.split("_")[1])
    elif sound_id.startswith("adrian_"):
        return generate_adrian(sound_id.split("_")[1])
        
    return AudioSegment.silent(duration=1000)

# ------------------------------------------------------------
# Text-to-speech & Processing
# ------------------------------------------------------------
async def text_to_speech(text, voice="en-IN-NeerjaNeural"):
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    temp_file.close()
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(temp_file.name)
    audio = AudioSegment.from_mp3(temp_file.name)
    os.unlink(temp_file.name)
    return audio

async def build_audiagram(filename, concept_name, script):
    print(f"📦 Processing: {concept_name}...")
    audiagram_audio = AudioSegment.silent(duration=500)
    
    for line in script:
        line = line.strip()
        if not line:
            continue
        
        if line.startswith("<sound:"):
            sound_id = line.split(":")[1].split(">")[0].strip()
            print(f"  🔊 Injecting plot: {sound_id}")
            sound_effect = route_sound(sound_id)
            audiagram_audio += sound_effect
            audiagram_audio += AudioSegment.silent(duration=500)
        else:
            speech = await text_to_speech(line)
            audiagram_audio += speech
            audiagram_audio += AudioSegment.silent(duration=400)
    
    # Save in the parent directory of the scripts folder
    current_directory = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    destination_path = os.path.join(current_directory, filename)
    audiagram_audio.export(destination_path, format="mp3")
    print(f"💾 Saved to: {destination_path}\n")
