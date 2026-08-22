import serial
import time
import wave
import matplotlib.pyplot as plt

# ==========================================
# CONFIGURATION
# ==========================================
PORT_SERIAL = 'COM3'  # <-- Change to your actual COM port
BAUD_RATE = 115200
RECORD_TIME = 5       # Recording duration in seconds

audio_data = bytearray()

try:
    board = serial.Serial(PORT_SERIAL, BAUD_RATE)
    print(f"Connected to {PORT_SERIAL}.")

    time.sleep(1)  # Wait for the connection to stabilize
    board.reset_input_buffer()  # Clear any garbage data in the buffer

    print(f"🔴 RECORDING FOR {RECORD_TIME} SECONDS... (Speak normally)")
    start_time = time.time()

    while time.time() - start_time < RECORD_TIME:
        bytes_available = board.in_waiting
        if bytes_available > 0:      
            chunk = board.read(bytes_available)
            audio_data.extend(chunk)

    stop_time = time.time()
    board.close()
    print("Recording finished!")

except Exception as e:
    print(f"Error: {e}")
    exit()

# ==========================================
# CALCULATING REAL PERFORMANCE
# ==========================================
real_time = stop_time - start_time

sampling_rate = int(len(audio_data) / real_time) 

print("-" * 40)
print(f"Captured: {len(audio_data)} samples")
print(f"Execution time: {real_time:.3f} seconds")
print(f"Achieved Sampling Rate: {sampling_rate} Hz")
print("-" * 40)

# ==========================================
# SAVING AUDIO FILE (.WAV)
# ==========================================
file_name = "raw_audio_signal.wav"
with wave.open(file_name, 'wb') as wav_file:
    wav_file.setnchannels(1)           
    wav_file.setsampwidth(1)           
    wav_file.setframerate(sampling_rate) 
    wav_file.writeframes(audio_data)  

print(f"File saved as: '{file_name}'. You can now listen to it!")

# ==========================================
# DISPLAY GRAPH (First 1000 samples)
# ==========================================
plot_values = list(audio_data)

plt.figure(figsize=(10, 4))
plt.plot(plot_values[:1000], color='blue', linewidth=1)
plt.title("Sound Wave Detail (First 1000 readings)")
plt.xlabel("Sample Number")
plt.ylabel("Value (0-255)")
plt.ylim(0, 255)
plt.axhline(y=127, color='red', linestyle='--', linewidth=1, label='Silence Line (~1.65V)')
plt.legend()
plt.tight_layout()

plt.show()
