# Curio AI Co-Teacher

An intelligent classroom assistant that provides both autonomous and voice-command capabilities for educational environments.

## 🎯 Features

### Autonomous Brain
- **Continuous Analysis**: Monitors classroom audio in real-time
- **Proactive Actions**: Automatically generates quizzes, images, and summaries
- **Context Awareness**: Tracks topics, phases, and learning progress
- **State Management**: Maintains session memory and planning

### Voice Commands
- **Wake Word Detection**: Responds to "Hey Curio" or custom wake words
- **Command Processing**: Handles quiz generation, image search, and summaries
- **Real-time Results**: Immediate feedback via WebSocket streaming

### Web Interface
- **Start/Stop Controls**: Simple system management
- **Real-time Results**: Live display of autonomous and voice results
- **Connection Status**: WebSocket connection monitoring
- **Responsive Design**: Works on desktop and mobile devices

## 🏗️ Architecture

```
curio_ai_co_teacher/
├── backend.py              # FastAPI backend with WebSocket support
├── frontend.html           # Web interface
├── brain.py               # Autonomous brain with LangGraph
├── brain_state.py         # State management
├── audio/                 # Audio processing components
│   ├── orchestrator.py    # Audio coordination
│   ├── recorder.py        # Audio capture
│   ├── wakeword.py        # Wake word detection
│   └── transcriber.py     # Speech-to-text
├── tools/                 # AI tools
│   ├── quiz_tool/         # Quiz generation
│   ├── images_tool/       # Image search and generation
│   └── summary_tool/      # Text summarization
└── config/                # Configuration
    └── settings.py        # Environment settings
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Setup

Create a `.env` file with the following variables:

```env
# API Keys
GOOGLE_SEARCH_API_KEY=your_google_search_key
GOOGLE_CX=your_google_cx
GEMINI_API_KEY=your_gemini_api_key
PICOVOICE_API_KEY=your_picovoice_key

# File Paths
WAKEUP_WORD_PATH=path/to/wakeword.ppn
FOLDER_PATH=path/to/storage

# Appwrite Configuration
APPWRITE_API_KEY=your_appwrite_key
APPWRITE_PROJECT_ID=your_project_id
APPWRITE_REGION=your_region
APPWRITE_BUCKET_ID=your_bucket_id

# Unsplash
UNSPLASH_ACCESS_KEY=your_unsplash_key
```

### 3. Run the System

```bash
python run.py
```

Or directly:

```bash
python backend.py
```

### 4. Access the Interface

Open your browser and navigate to:
```
http://localhost:8000
```

## 🎮 Usage

### Starting the System

1. Click **"Start System"** to begin:
   - Audio recording starts
   - Wake word detection activates
   - Autonomous brain begins monitoring

2. The system will:
   - Continuously analyze classroom audio
   - Generate proactive suggestions
   - Respond to voice commands

### Voice Commands

Say the wake word followed by commands like:
- "Hey Curio, generate a quiz about photosynthesis"
- "Hey Curio, show me images of the solar system"
- "Hey Curio, summarize today's lesson"

### Monitoring Results

- **Voice Results**: Immediate display of command responses
- **Autonomous Results**: Proactive suggestions from the AI brain
- **Connection Status**: Real-time WebSocket connection monitoring

### Stopping the System

Click **"Stop System"** to:
- Stop audio recording
- Disable wake word detection
- Halt autonomous brain processing

## 🔧 API Endpoints

### REST Endpoints

- `POST /start` - Start the system
- `POST /stop` - Stop the system
- `GET /status` - Get system status
- `GET /health` - Health check
- `GET /last_autonomous_result` - Get latest autonomous result
- `GET /last_voice_result` - Get latest voice result

### WebSocket Endpoints

- `ws://localhost:8000/ws/autonomous` - Autonomous brain results
- `ws://localhost:8000/ws/voice` - Voice command results

## 🧠 Autonomous Brain

The autonomous brain uses LangGraph to create a continuous processing loop:

1. **Analyze**: Process live transcription
2. **Plan**: Generate helpful actions
3. **Decide**: Prioritize actions
4. **Execute**: Run tools (quiz, image, summary)
5. **Monitor**: Track progress and update state

### Brain State

The brain maintains comprehensive state including:
- Current context (topic, phase, questions)
- Session memory (concepts, questions, resources)
- Planning (queued actions, priorities)
- Execution monitoring (completed/failed actions)
- Meta-cognition (reasoning traces, confidence scores)

## 🎤 Audio System

### Components

- **Recorder**: Captures 16kHz mono audio
- **Wake Word**: Porcupine-based detection
- **Transcriber**: Whisper-based speech-to-text
- **Orchestrator**: Coordinates all audio components

### Features

- Continuous recording with session management
- Non-disruptive command capture
- Live transcription capabilities
- Automatic WAV conversion and storage

## 🛠️ Tools

### Quiz Generator
- Creates multiple-choice questions
- Supports various topics and complexity levels
- Integrates with current class context

### Image Generator
- Multi-source image search (FAISS, Google, Unsplash, Openverse)
- CLIP-based relevance scoring
- Automatic database updates

### Summary Agent
- Generates class summaries
- Supports date range queries
- Maintains historical summaries

## 🔒 Security Considerations

- All API keys should be stored in environment variables
- WebSocket connections are not authenticated (suitable for local use)
- Audio data is stored locally and can be configured for encryption

## 🐛 Troubleshooting

### Common Issues

1. **Audio not working**: Check microphone permissions and PyAudio installation
2. **Wake word not detected**: Verify Porcupine API key and wake word file
3. **WebSocket disconnections**: Check network stability and firewall settings
4. **AI tools failing**: Verify API keys and internet connectivity

### Logs

Check the console output for detailed logging information. The system logs:
- Audio processing status
- WebSocket connections
- AI tool execution
- Error messages and stack traces

## 📝 Development

### Adding New Tools

1. Create tool in `tools/` directory
2. Import in `brain.py`
3. Add execution logic in `execute_node`
4. Update WebSocket result formatting

### Customizing the Brain

Modify `brain.py` to:
- Add new analysis capabilities
- Implement custom planning logic
- Create specialized execution nodes
- Enhance state management

## 📄 License

This project is for educational and research purposes. Please ensure compliance with all API terms of service and local regulations regarding audio recording and AI usage in educational settings.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the logs for error messages
3. Verify all dependencies are installed
4. Ensure all API keys are valid and active
"# Curio-AI-Co-Teacher" 
