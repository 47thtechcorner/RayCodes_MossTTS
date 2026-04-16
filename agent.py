import os
import sys
import time
import subprocess
import ollama
import pygame

# Configuration
MODEL = "llama3.2:1b"
REFERENCE_AUDIO = "ref.wav"
OUTPUT_AUDIO_DIR = "generated_audio"
OUTPUT_AUDIO_PATH = os.path.join(OUTPUT_AUDIO_DIR, "moss_tts_nano_output.wav")

def get_llm_response(objection):
    """Passes the objection to Ollama and returns a concise response."""
    print(f"--- Processing LLM Response for: '{objection}' ---")
    start_time = time.time()
    
    # Strict system instructions for speed and conciseness
    system_prompt = (
        "You are a concise, empathetic B2B sales agent. "
        "Address the customer's objection in 1 short sentence. "
        "Do not use <think> tags or reasoning traces. Respond ONLY with the direct text."
    )
    
    response = ollama.chat(model=MODEL, messages=[
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': objection},
    ])
    
    content = response['message']['content'].strip()
    # Clean up any potential <think> tags if model ignores system prompt
    if "<think>" in content:
        content = content.split("</think>")[-1].strip()
        
    end_time = time.time()
    print(f"LLM Response: {content}")
    print(f"LLM Latency: {end_time - start_time:.2f}s")
    return content

def generate_tts(text):
    """Calls MOSS-TTS-Nano CLI to generate audio."""
    print(f"--- Generating TTS Audio ---")
    start_time = time.time()
    
    # Ensure output directory exists
    if not os.path.exists(OUTPUT_AUDIO_DIR):
        os.makedirs(OUTPUT_AUDIO_DIR)

    # Command as defined by MOSS-TTS-Nano docs
    cmd = [
        "moss-tts-nano", "generate",
        "--prompt-speech", REFERENCE_AUDIO,
        "--text", text,
        "--output", OUTPUT_AUDIO_PATH
    ]
    
    try:
        subprocess.run(cmd, check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        print(f"Error calling MOSS-TTS-Nano: {e.stderr.decode()}")
        sys.exit(1)
    except FileNotFoundError:
        print("Error: 'moss-tts-nano' command not found. Did you run setup.sh and activate the environment?")
        sys.exit(1)

    end_time = time.time()
    print(f"TTS Latency: {(end_time - start_time):.2f}s")

def play_audio():
    """Plays the generated audio file using pygame."""
    if os.path.exists(OUTPUT_AUDIO_PATH):
        print(f"--- Playing Response Audio ---")
        pygame.mixer.init()
        pygame.mixer.music.load(OUTPUT_AUDIO_PATH)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        pygame.mixer.quit()
    else:
        print(f"Error: Output audio file {OUTPUT_AUDIO_PATH} not found.")

def main():
    if len(sys.argv) < 2:
        print("Usage: python agent.py \"[customer objection]\"")
        sys.exit(1)
        
    objection = sys.argv[1]
    
    if not os.path.exists(REFERENCE_AUDIO):
        print(f"Error: '{REFERENCE_AUDIO}' not found. Please place a 5-second voice clip in the root directory.")
        sys.exit(1)

    total_start_time = time.time()
    
    # 1. Get LLM response
    response_text = get_llm_response(objection)
    
    # 2. Generate TTS
    generate_tts(response_text)
    
    # 3. Play audio
    play_audio()
    
    total_end_time = time.time()
    print(f"\nTotal Pipeline Latency: {(total_end_time - total_start_time):.2f}s")

if __name__ == "__main__":
    main()
