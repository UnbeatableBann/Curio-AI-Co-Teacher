"""
Autonomous Audio Assistant Main Script

This script initializes and runs an autonomous audio-based assistant 
using Google's Generative AI (Gemini) and a modular audio processing system.

How it works:
1. The script initializes the LLM (Large Language Model) with Google Gemini 2.0 Flash.
2. It sets up the ContextManager, which integrates audio orchestrators, 
   the recorder, and wake word detection.
3. The assistant starts listening for user input triggered by the wake word.
4. Independently, the assistant periodically performs autonomous actions 
   at defined intervals, such as deciding next actions and anticipating 
   future needs.
5. The system runs continuously until interrupted by the user (e.g., Ctrl+C),
   at which point it safely stops listening and shuts down.

"""


import time

from audio.orchestrator import orchestrators
from audio.recorder import recorder
from audio.wakeword import wake

from config.settings import settings
from langchain_google_genai import ChatGoogleGenerativeAI
from context_manager import ContextManager


def main():
    # Initialize LLM and agent
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        api_key=settings.GEMINI_API_KEY,
    )

    # Initialize ContextManager
    context_manager = ContextManager(llm, orchestrators, recorder, wake)

    # Start ContextManager
    context_manager.start_listening()

    # --- Autonomous Behavior Setup ---
    last_autonomous_check = time.time()
    autonomous_interval = 15  # seconds

    try:
        while True:
            current_time = time.time()
            # Check if it's time for an autonomous action
            if current_time - last_autonomous_check > autonomous_interval:
                print("--- Triggering Autonomous Actions ---")
                context_manager.decide_action()
                context_manager.anticipate_future_needs()
                last_autonomous_check = current_time

            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping...")
    finally:
        context_manager.stop_listening()


if __name__ == "__main__":
    main()