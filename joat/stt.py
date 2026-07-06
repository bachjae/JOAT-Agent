import speech_recognition as sr
from faster_whisper import WhisperModel
import os
import tempfile
import wave

class STTManager:
    def __init__(self, model_size="base"):
        print(f"[STT] Loading faster-whisper model '{model_size}'...")
        # 'cpu' is safe for all machines, use 'cuda' if user has NVIDIA GPU
        # compute_type="int8" is good for speed/memory on CPU
        self.model = WhisperModel(model_size, device="cpu", compute_type="int8")
        self.recognizer = sr.Recognizer()
        print("[STT] Model loaded.")

    def setup_mic(self):
        self.mic = sr.Microphone()
        with self.mic as source:
            print("[STT] Adjusting for ambient noise...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

    def listen_and_transcribe(self, timeout=None, phrase_time_limit=10):
        """
        Listens to the microphone and transcribes the audio using faster-whisper.
        Returns the transcribed text.
        """
        if not hasattr(self, 'mic'):
            self.setup_mic()

        with self.mic as source:
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            except sr.WaitTimeoutError:
                return ""

        return self._transcribe_audio(audio)

    def _transcribe_audio(self, audio: sr.AudioData) -> str:
        # Save audio to a temporary WAV file for faster-whisper
        temp_dir = tempfile.gettempdir()
        temp_path = os.path.join(temp_dir, "joat_temp_audio.wav")

        with open(temp_path, "wb") as f:
            f.write(audio.get_wav_data())

        try:
            # Transcribe
            segments, info = self.model.transcribe(temp_path, beam_size=5, language="en")

            text = " ".join([segment.text for segment in segments])
            return text.strip()
        finally:
            # Clean up
            try:
                os.remove(temp_path)
            except OSError:
                pass

if __name__ == "__main__":
    stt = STTManager()
    print("Say something:")
    result = stt.listen_and_transcribe()
    print(f"You said: {result}")
