"""
Voice-Activated LangChain Agent

This script integrates wake word detection, audio recording, and a LangChain agent
powered by Google's Gemini model. Once the wake word is detected, spoken commands
are transcribed and passed to the agent, which can perform tasks using two tools:

    - QuizGenerator: Generates a quiz based on user input (topic chosen automatically).
    - ImageGenerator: Generates an image from a natural language description.

Key Components:
    • Wake word detection (start/stop listening on voice trigger).
    • Audio recorder (handles microphone input).
    • Orchestrator (coordinates transcription and command handling).
    • LangChain agent with custom tools for quiz and image generation.

Usage:
    Run this script directly to start the voice-activated assistant.
    Say the wake word to activate it, then issue a command such as:
        - "Make me a quiz"
        - "Create an image of a cat astronaut"

The program will continue running until interrupted (Ctrl+C), at which point it
shuts down gracefully, stopping the recorder, wake detector, and orchestrator.

Dependencies:
    - langchain
    - langchain_google_genai
    - custom audio and tools modules

"""


import time
import asyncio

from audio.orchestrator import orchestrators
from audio.recorder import recorder
from audio.wakeword import wake

from config.settings import settings
from tools.images_tool.visual_generator import image_generator_tool
from tools.quiz_tool.quiz_generator import quiz_generator_tool

from langchain.agents import Tool, initialize_agent
from langchain_google_genai import ChatGoogleGenerativeAI


def main():
    # --- LangChain Agent Setup ---

    # Define tools for the agent
    tools = [
        Tool(
            name="QuizGenerator",
            func=quiz_generator_tool,
            description=(
                "Generate a quiz. Just send the quiz query, "
                "it will decide the topic. DO NOT GIVE SPECIFIED TOPIC."
            ),
        ),
        Tool(
            name="ImageGenerator",
            func=lambda query: asyncio.run(image_generator_tool(query)),  # Ensure async function is awaited
            description="Generate a image based on the image query.",
        ),
    ]

    # Initialize LLM and agent
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        api_key=settings.GEMINI_API_KEY,
    )
    agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)

    # Callback to handle transcribed command
    def on_command(text):
        print(f"Command recognized: {text}")
        try:
            result = agent.run(text)
            print("Agent result:", result)
        except Exception as e:
            print("Agent error:", e)

    # Attach the callback to orchestrator
    orchestrators.command_callback = on_command

    # Start wake detector
    wake.start(callback=orchestrators.on_wake_word_detected)
    orchestrators.attach_wake_detector(wake)

    # Start audio recorder - make sure your microphone is configured
    recorder.start()
    print("Recording... Press Ctrl+C to stop.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping...")
    finally:
        recorder.stop()
        recorder.close()
        wake.stop()
        result = orchestrators.stop_and_finalize(transcribe_full=True)
        print("Finalization result:", result)


if __name__ == "__main__":
    main()
