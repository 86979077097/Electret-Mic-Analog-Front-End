# Electret Microphone Analog Front-End & ATmega328P Audio Interface

This project demonstrates a complete end-to-end system for capturing voice audio using an electret microphone, amplifying and conditioning the analog signal, digitizing it via an ATmega328P microcontroller (using Bare Metal Assembly), and saving it as a `.wav` file using Python.

## 🛠️ Hardware Design (The Analog Front-End)

The repository includes two circuit schematics to demonstrate the progression from theory to a practical, microcontroller-friendly module:

### 1. Dual-Supply Concept (Theoretical & Easy to Understand)
Uses a symmetric +/- 5V supply. This demonstrates the pure op-amp amplification (gain) and active filtering without the complexity of DC offsets and virtual grounds. It is the best starting point to understand the core AC logic of the circuit.

![Theoretical Schematic with Dual Supply](schema_dual.png.jpeg)

---

### 2. Single-Supply 5V Version (Practical Module for Microcontrollers)
This is the main circuit built and tested for this project. Since microcontrollers (like ATmega328P or Arduino) cannot read negative voltages, this circuit adapts the theoretical model for digital systems:
* Uses a single **5V supply**.
* Creates a **2.5V Virtual Ground** for the operational amplifiers using DC blocking capacitors to prevent the op-amps from saturating.
* Applies an active band-pass filter (approx. 300 Hz to 3.5 kHz) optimized for human voice.
* Provides a stable **Total Gain of ~26 dB** (approx. 20x amplification).
* Features an output AC coupling stage that re-centers the final audio signal at exactly **1.65V**, placing it perfectly in the middle of a 3.3V ADC reading window.

![Practical Schematic with Single 5V Supply](schema_5v.png.jpeg)

## Firmware (ATmega328P Assembly)

The microcontroller is programmed in pure AVR Assembly for maximum performance and minimum overhead. 
* **ADC Configuration:** Set to Free Running mode. With a 16 MHz clock and a 128 prescaler, the ADC takes 13 clock cycles per conversion, yielding a highly stable sampling rate of **~9615 Hz**.
* **UART Communication:** Configured at **115200 bps** (`U2X0` enabled) to quickly offload the raw 8-bit (`ADCH`) audio data to the PC without bottlenecking the ADC.
* **PWM Output (Draft):** The code also configures Fast PWM on Timer0 (Pin 3), mirroring the ADC readings in real-time for testing purposes.

## Software (Python WAV Recorder)

The provided Python script (`record_audio.py`) acts as the receiver. It:
* Reads the raw binary stream from the UART port at high speed using a bytearray for zero-bottleneck performance.
* Dynamically calculates the exact sampling rate achieved during the session.
* Wraps the raw byte stream into a standard 8-bit Mono `.wav` audio file. (Note: 8-bit WAV files use unsigned values where 128 represents absolute silence, perfectly matching our hardware's 1.65V DC offset).
* Uses `matplotlib` to plot the first 1000 samples, allowing you to visually verify the waveform.

## How to Use

1. Flash the `.asm` code to your ATmega328P.
2. Build the Single-Supply analog circuit and connect its output to the ATmega's ADC pin.
3. Connect the ATmega to your PC via a USB-to-Serial adapter.
4. Update the `PORT_SERIAL` variable in the Python script.
5. Run the Python script, speak into the microphone for 5 seconds, and listen to the generated `raw_audio_signal.wav`!
