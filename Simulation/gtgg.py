import numpy as np
from scipy.io.wavfile import write

# Load LTspice data
t, v = np.loadtxt("semester_3_project_take_2.txt", skiprows=1, unpack=True)

# Determine sample rate from time step
dt = t[1] - t[0]
fs = int(1.0 / dt)

# Normalize to -1..1 for audio
v_norm = v / np.max(np.abs(v))

# Save as 16-bit WAV
write("ltspice_audio.wav", fs, (v_norm * 32767).astype(np.int16))
