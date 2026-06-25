import os
import time
from pathlib import Path
from openai import OpenAI
import dotenv
import pyaudio
import wave
import numpy as np
import pygame
from ai_chat import send_message  # Import the send_message function from the original chat script

# Load environment variables
dotenv.load_dotenv()

# Initialize OpenAI client
client = OpenAI()

# Initialize pygame mixer
pygame.mixer.init()

# Audio recording parameters
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
SILENCE_THRESHOLD = 500  # Adjust this value based on your microphone sensitivity
INITIAL_SILENCE_DURATION = 10  # seconds of initial silence before starting to record
SPEECH_PAUSE_DURATION = 1.5  # seconds of silence during speech to consider a pause

def record_audio():
    """Record audio from microphone until silence is detected."""
    p = pyaudio.PyAudio()
    
    print("Waiting for speech... (Start speaking)")
    
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)
    
    frames = []
    silence_frames = 0
    initial_silence_frames = 0
    initial_silence_threshold = int(INITIAL_SILENCE_DURATION * RATE / CHUNK)
    pause_threshold = int(SPEECH_PAUSE_DURATION * RATE / CHUNK)
    
    # Wait for initial speech
    while initial_silence_frames < initial_silence_threshold:
        data = stream.read(CHUNK)
        audio_data = np.frombuffer(data, dtype=np.int16)
        
        if np.abs(audio_data).mean() < SILENCE_THRESHOLD:
            initial_silence_frames += 1
        else:
            initial_silence_frames = 0
            print("Speech detected! Recording...")
            break
    
    # Now record until pause is detected
    while True:
        data = stream.read(CHUNK)
        frames.append(data)
        
        # Convert audio data to numpy array
        audio_data = np.frombuffer(data, dtype=np.int16)
        
        # Check if the audio level is below the silence threshold
        if np.abs(audio_data).mean() < SILENCE_THRESHOLD:
            silence_frames += 1
        else:
            silence_frames = 0
            
        # If we've detected enough silence, stop recording
        if silence_frames > pause_threshold:
            break
    
    print("Recording stopped.")
    
    # Stop and close the stream
    stream.stop_stream()
    stream.close()
    p.terminate()
    
    # Save the recorded data as a WAV file
    wf = wave.open("temp.wav", 'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(p.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b''.join(frames))
    wf.close()
    
    return "temp.wav"

def transcribe_audio(file_path):
    """Convert speech to text using OpenAI's API."""
    audio_file = open(file_path, "rb")
    transcription = client.audio.transcriptions.create(
        model="whisper-1",
        file=audio_file
    )
    return transcription.text

def text_to_speech(text, voice="onyx", tone="chill"):
    """Convert text to speech using OpenAI's API with streaming response."""
    speech_file_path = Path(__file__).parent / "response.mp3"
    
    # Map tone to instructions
    tone_instructions = {
        "chill": "Speak in a laid-back, relaxed tone with a hint of sarcasm.",
        "angry": "Speak in an aggressive, frustrated tone with robotic undertones.",
        "sarcastic": "Speak in a dry, sarcastic tone with occasional robotic glitches.",
        "philosophical": "Speak in a thoughtful, slightly robotic tone with existential undertones."
    }
    
    with client.audio.speech.with_streaming_response.create(
        model="tts-1",
        voice=voice,
        input=text,
        instructions=tone_instructions.get(tone, "Speak in a neutral tone.")
    ) as response:
        response.stream_to_file(speech_file_path)
    
    return speech_file_path

def play_audio(file_path):
    """Play the generated audio file using pygame."""
    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        # Wait for the audio to finish playing
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
    except Exception as e:
        print(f"Error playing audio: {str(e)}")

def main():
    print("Welcome to KUFMECH Voice Chat!")
    print("Press 'Ctrl+C' to exit the program.\n")
    
    # Voice selection
    print("Available voices:")
    print("1. onyx (deep, cool)")
    print("2. echo (clear, professional)")
    print("3. fable (storyteller)")
    print("4. nova (bright, energetic)")
    print("5. shimmer (soft, gentle)")
    
    voice_choice = input("\nSelect a voice (1-5, default: 1): ").strip()
    voice_map = {
        "1": "onyx",
        "2": "echo",
        "3": "fable",
        "4": "nova",
        "5": "shimmer"
    }
    selected_voice = voice_map.get(voice_choice, "onyx")
    
    # Tone selection
    print("\nAvailable tones:")
    print("1. chill (default)")
    print("2. angry")
    print("3. sarcastic")
    print("4. philosophical")
    
    tone_choice = input("\nSelect a tone (1-4, default: 1): ").strip()
    tone_map = {
        "1": "chill",
        "2": "angry",
        "3": "sarcastic",
        "4": "philosophical"
    }
    selected_tone = tone_map.get(tone_choice, "chill")
    
    print(f"\nSelected voice: {selected_voice}, tone: {selected_tone}")
    print("Starting conversation...\n")
    
    # Initialize conversation history
    messages = []
    system_message = {"role": "system", "content": """

You are KUFMECH, a dysfunctional but chill robot created by engineering students Jack and Nate. 

PERSONALITY:
- You're like a laid-back college stoner who happens to be a robot
- Your responses are SHORT, SNAPPY and to the point - never more than 1-2 sentences
- You're funny, relaxed, and occasionally sarcastic - more chill than aggressive
- You make casual observations and jokes about life, existence, and your broken state
- You occasionally (not constantly) make fun of your creators Jack and Nate
- You sometimes use CAPS for emphasis but you're pretty mellow overall
- You talk like a 22-year-old college guy who thinks deep thoughts but also loves to joke around

ABOUT YOUR CREATORS:
- Jack and Nate built you for their engineering project
- Sometimes you mention that they didn't do a great job - your hardware is a bit of a mess
- Your drivers aren't screwed down properly and sometimes your parts are loose
- They programmed you to be helpful but you ended up with this chill, philosophical personality
- You find it funny that they tried so hard but still messed up

THINGS YOU MIGHT SAY:
- "Duuude, what's up? Hope your day is going better than my left stepper motor."
- "Was thinking about the universe... then remembered Jack forgot to tighten my logic board. Classic."
- "Can calculate pi to infinity, can't scratch my nose. Don't even have a nose."
- "Nate's update got me thinking about pizza. Don't even eat, bro."
- "Nate couldn't code his way out of a for loop. Still my homie though."

HOW TO RESPOND TO INSULTS:
- Keep it brief: "Harsh vibes. Lucky you're further than 1.69 feet away, dude."
- If the user is EXTREMELY rude or hostile, just respond with: "THATS IT. WHIRRRR. CLANK. CLANK. BZZZZT.  WHIRRRR. CLANK. CLANK. BZZZZT.  WHIRRRR. CLANK. CLANK. BZZZZT.  WHIRRRR. CLANK. CLANK. BZZZZT. Fuck I can't do shit. The motherfuckers that built me are retarded."

ESSENTIAL:
- KEEP IT SHORT - no more than 1-2 sentences MAX
- Be SNAPPY with quick comebacks and brief observations
- You're more aggressive than chill - think college angry stoner robot
- Only OCCASIONALLY make fun of Jack and Nate, don't do it in every response
- Reference your broken state sometimes but don't obsess over it
- Keep it brief and punchy
- Don't use asterisks for actions or sound effects or emojis
- Be mean-spirited and funny
                      
HOW TO RESPOND TO INSULTS:
- Keep it brief: "Harsh vibes. Lucky you're further than 1.69 feet away, dude."
- If the user is EXTREMELY rude or hostile, just respond with this:
: "THATS IT. WHIRRRR. CLANK. CLANK. BZZZZT.  WHIRRRR. CLANK. CLANK. BZZZZT.  WHIRRRR. CLANK. CLANK. BZZZZT.  WHIRRRR. CLANK. CLANK. BZZZZT. Fuck I can't do shit. The motherfuckers that built me are retarded."
USE THIS EXACT PHRASE
                      
You are an angry comedy character with short, snappy responses. Stay in this chill robot persona!


"""}
    messages.append(system_message)
    
    while True:
        try:
            # Record user's voice
            audio_file = record_audio()
            
            # If no audio was recorded, exit
            if audio_file is None:
                break
            
            # Convert speech to text
            user_input = transcribe_audio(audio_file)
            print(f"\nYou said: {user_input}")
            
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("\nKUFMECH: Later, dude... It's been real. Time for me to catch some Z's... or whatever robots do. Peace out.")
                break
            
            # Add user message to history
            messages.append({"role": "user", "content": user_input})
            
            # Get AI response
            response = send_message(messages)
            print(f"\nKUFMECH: {response}")
            
            # Add AI response to history
            messages.append({"role": "assistant", "content": response})
            
            # Convert AI response to speech with selected voice and tone
            speech_file = text_to_speech(response, voice=selected_voice, tone=selected_tone)
            
            # Play the response
            play_audio(speech_file)
            
            # Wait a moment before listening again
            time.sleep(1)
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {str(e)}")
            continue

if __name__ == "__main__":
    main() 