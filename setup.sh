#!/bin/bash

# Exit on error
set -e

echo "[1/3] Cloning MOSS-TTS-Nano..."
git clone https://github.com/OpenMOSS/MOSS-TTS-Nano.git

echo "[2/3] Installing MOSS-TTS-Nano and its dependencies..."
cd MOSS-TTS-Nano
pip install -r requirements.txt
pip install -e .
cd ..

echo "[3/3] Installing agent requirements (Ollama & Playsound)..."
pip install ollama playsound

echo "✅ Setup complete! Please ensure Ollama is running and you have pulled llama3.2:1b."
echo "Note: Place a short voice clip named 'ref.wav' in this directory for voice cloning."
