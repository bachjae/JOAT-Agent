import sys
import threading
import time
from PyQt6.QtWidgets import QApplication

from joat.ui import OrbWidget
from joat.stt import STTManager
from joat.llm import LLMManager
from joat.tts import TTSManager

class JOATController:
    def __init__(self, orb: OrbWidget):
        self.orb = orb

        # Initialize modules
        # Using a smaller model for wake word/general STT to keep it fast
        self.stt = STTManager(model_size="base")
        self.llm = LLMManager()
        self.tts = TTSManager()

        self.running = True
        self.wake_words = ["joat", "jot", "joke", "joe"] # Common misheard variations

    def start(self):
        """Starts the background listening thread."""
        thread = threading.Thread(target=self._listen_loop, daemon=True)
        thread.start()

    def _listen_loop(self):
        print("[JOAT] Background listener started. Waiting for wake word...")
        self.orb.set_state("idle")

        while self.running:
            try:
                # 1. Listen for wake word
                text = self.stt.listen_and_transcribe(timeout=1, phrase_time_limit=3)
                if not text:
                    continue

                text_lower = text.lower()

                # Check if wake word is in the transcribed text
                if any(word in text_lower for word in self.wake_words):
                    print(f"[JOAT] Wake word detected in: '{text}'")
                    self._handle_interaction()
                else:
                    # Optional debug logging for non-wake words
                    # print(f"[JOAT] Heard: {text} (ignoring)")
                    pass
            except Exception as e:
                print(f"[JOAT] Error in listen loop: {e}")
                time.sleep(1)

    def _handle_interaction(self):
        """Handles the sequence: Listen -> Think -> Speak."""
        # 1. Listening phase
        self.orb.set_state("listening")
        # Play a soft ding? Optional. Let's just rely on the visual orb for now.
        print("[JOAT] Ready for command...")

        # Listen for the actual command (give user 10 seconds to speak)
        command = self.stt.listen_and_transcribe(timeout=5, phrase_time_limit=15)

        if not command:
            print("[JOAT] No command heard.")
            self.orb.set_state("idle")
            return

        print(f"[JOAT] Command: {command}")

        # 2. Thinking phase (LLM)
        self.orb.set_state("thinking")
        response = self.llm.query(command)
        print(f"[JOAT] Response: {response}")

        # 3. Speaking phase (TTS)
        self.orb.set_state("speaking")
        self.tts.speak(response)

        # 4. Return to idle
        self.orb.set_state("idle")

def main():
    # PyQt requires QApplication to run in the main thread
    app = QApplication(sys.argv)

    # Initialize the UI
    orb = OrbWidget()

    # Initialize and start the controller
    controller = JOATController(orb)
    controller.start()

    # Start the PyQt event loop
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
