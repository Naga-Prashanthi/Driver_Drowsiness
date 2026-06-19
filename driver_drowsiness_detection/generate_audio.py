import wave
import struct
import math
import os

sample_rate = 44100.0
duration = 1.0
freq = 600.0

alarm_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alarm.wav")
wavef = wave.open(alarm_path, 'w')
wavef.setnchannels(1)
wavef.setsampwidth(2)
wavef.setframerate(sample_rate)

for i in range(int(duration * sample_rate)):
    # Alternating beep
    if (i // (sample_rate / 4)) % 2 == 0:
        value = int(32767.0 * math.cos(freq * math.pi * float(i) / float(sample_rate)))
    else:
        value = 0
    data = struct.pack('<h', value)
    wavef.writeframesraw(data)

wavef.writeframes(b'')
wavef.close()
