# Offline AI Call Center MVP

An offline, CPU-friendly AI call center agent designed for ultra-low latency on old laptops. This project uses Ollama for high-speed local processing and MOSS-TTS-Nano for high-quality voice cloning and text-to-speech.

## 🚀 Tech Stack
- **Python**: Core logic.
- **Ollama**: Local LLM execution (using `llama3.2:1b`).
- **MOSS-TTS-Nano**: Zero-shot voice cloning and TTS.
- **Playsound**: Low-overhead audio playback.

## 🛠️ Setup Instructions

### 1. Prerequisites
- [Ollama](https://ollama.com/) installed and running.
- Python 3.9+ with `pip`.
- Git.

### 2. Install Dependencies
Run the provided setup script to clone the TTS engine and install requirements:
```bash
chmod +x setup.sh  # On Linux/WSL/MacOS
./setup.sh
```
*Note: On Windows CMD/PowerShell, `chmod` is not applicable. Instead, run the commands from `setup.sh` manually:*

```batch
git clone https://github.com/OpenMOSS/MOSS-TTS-Nano.git
cd MOSS-TTS-Nano
pip install -r requirements.txt
pip install -e .
cd ..
pip install ollama playsound
```

### 3. Pull the Ollama Model
Ensure you have the small, fast model pulled:
```bash
ollama pull llama3.2:1b
```

### 4. Prepare Voice Reference
Place a 5-10 second `.wav` file named `ref.wav` in the root directory. This will be used for voice cloning.

## 💻 How to Run

Execute the `agent.py` script and pass a customer objection as an argument:

```bash
python agent.py "Your pricing is way too high for our budget."
```

## 📂 File Explanation
- `agent.py`: The heart of the project. It handles the LLM prompt, calls the TTS engine via subprocess, and plays the output.
- `setup.sh`: Automates the installation of MOSS-TTS-Nano and Python libraries.
- `ref.wav`: (User-provided) The reference voice for the AI agent.
- `generated_audio/`: Directory where the AI responses are saved.

## 🎯 Use Cases
- **Local Customer Service Triage**: Handle basic queries without internet or privacy concerns.
- **Offline Sales Training**: Practice overcoming objections with a realistic AI trainer.
- **Edge Device Kiosks**: Power interactive help centers on low-power hardware.

## 🔮 Future Roadmap
- **Whisper integration**: Add local Speech-to-Text (STT) for hands-free interaction.
- **Streaming Audio**: Reduce latency further by streaming LLM chunks directly to TTS.
- **Custom Personas**: Easy-to-switch system prompts for different sales roles.

---
*Built for the tutorial: "Build an Offline AI Call Center on an Old Laptop"*
