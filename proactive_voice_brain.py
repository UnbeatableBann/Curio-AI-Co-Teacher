import time
import asyncio
import threading

from audio.orchestrator import orchestrators
from audio.recorder import recorder
from audio.wakeword import wake

from config.settings import settings
from tools.images_tool.visual_generator import image_generator_tool
from tools.quiz_tool.quiz_generator import quiz_generator_tool

from langchain.agents import Tool, initialize_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from brain import start_autonomous_brain  # your LangGraph-based brain




def main():
    # --- Setup LangChain Agent for Wake Word Commands ---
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
            func=lambda query: asyncio.run(image_generator_tool(query)),
            description="Generate an image based on the query.",
        ),
    ]

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        api_key=settings.GEMINI_API_KEY,
    )
    agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)

    # --- Callback for wake word activated commands ---
    def on_command(text):
        print(f"Wakeword Command recognized: {text}")
        try:
            result = agent.run(text)
            print("Agent result:", result)
        except Exception as e:
            print("Agent error:", e)

    orchestrators.command_callback = on_command

    # --- Start Wake Detector + Recorder ---
    wake.start(callback=orchestrators.on_wake_word_detected)
    orchestrators.attach_wake_detector(wake)
    recorder.start()
    print("Recording... Press Ctrl+C to stop.")

    # --- Start Curio Brain in Background ---
    brain_thread = threading.Thread(target=start_autonomous_brain, daemon=True)
    brain_thread.start()

    # --- Keep process alive ---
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
