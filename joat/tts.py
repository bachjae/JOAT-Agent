import asyncio
import os
import pyttsx3
import edge_tts
import pygame

class TTSManager:
    def __init__(self):
        # Initialize pyttsx3 as fallback
        self.offline_tts = pyttsx3.init()
        # You can customize the offline voice here if desired
        self.offline_tts.setProperty('rate', 170)

        # Initialize pygame mixer for audio playback
        pygame.mixer.init()

    def speak(self, text):
        """
        Attempts to use edge-tts for high-quality online TTS.
        Falls back to pyttsx3 if offline or if edge-tts fails.
        """
        print(f"[TTS] Speaking: {text}")
        try:
            # Run the async edge-tts logic synchronously
            asyncio.run(self._speak_edge(text))
        except Exception as e:
            print(f"[TTS] Edge-TTS failed: {e}. Falling back to offline TTS.")
            self._speak_offline(text)

    async def _speak_edge(self, text):
        # Choose a voice, e.g., 'en-US-AriaNeural' or 'en-US-ChristopherNeural'
        voice = 'en-US-AriaNeural'
        communicate = edge_tts.Communicate(text, voice)

        output_file = "temp_output.mp3"
        await communicate.save(output_file)

        # Play the audio file
        pygame.mixer.music.load(output_file)
        pygame.mixer.music.play()

        # Wait until playback finishes
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        # Clean up
        pygame.mixer.music.unload()
        try:
            os.remove(output_file)
        except OSError:
            pass

    def _speak_offline(self, text):
        self.offline_tts.say(text)
        self.offline_tts.runAndWait()

if __name__ == "__main__":
    # Test
    tts = TTSManager()
    tts.speak("Hello, I am JOAT. I am ready to help you.")
