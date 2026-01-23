from audio.wakeword import wake
from audio.recorder import recorder
from audio.orchestrator import orchestrators

def main():
    # Attach wake detector to orchestrator
    wake.start(callback=orchestrators.on_wake_word_detected)
    orchestrators.attach_wake_detector(wake)

    # Start recording audio
    recorder.start()

    print("System is running... Say the wake word to trigger command capture.")
    print("Press Ctrl+C to stop.")

    try:
        while True:
            pass  # keep alive
    except KeyboardInterrupt:
        print("Stopping...")
        recorder.close()
        wake.stop()
        result = orchestrators.stop_and_finalize(transcribe_full=True)
        print("Session finalized:", result)

if __name__ == "__main__":
    main()
