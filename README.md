# 🎙️ Voice Weather Assistant with Ollama & Streamlit

A sophisticated AI-powered voice assistant that uses Ollama's Qwen3 model to understand voice queries, reason through problems, and respond back through voice and a web interface.

## Features

✅ **Voice Input/Output**: Record questions via microphone and hear responses through speakers
✅ **Local LLM**: Uses Ollama's `qwen3:1.7b` model (no API keys needed)
✅ **Web Interface**: Beautiful Streamlit UI accessible through your browser
✅ **Agentic Loop**: The AI plans, acts, observes, and responds intelligently
✅ **Multi-tool Support**: Can check weather and execute system commands
✅ **Thinking out loud**: The agent speaks its thinking process step by step

## Prerequisites

Before running this project, ensure you have:

1. **Ollama Installed**: Download from [ollama.ai](https://ollama.ai)
2. **Python 3.8+**: For running the application
3. **Microphone & Speakers**: For voice functionality
4. **Internet**: For weather API and Google Speech Recognition

## Installation

### 1. Pull the Qwen3 Model in Ollama

```powershell
ollama pull qwen3:1.7b
```

### 2. Install Python Dependencies

```powershell
pip install -r requirements.txt
```

**Note**: On Windows, you might need to install audio drivers:
- For PyAudio, download pre-built wheels if pip fails: https://www.lfd.uci.edu/~gohlke/pythonlibs/
- Or use: `pip install pipwin` then `pipwin install pyaudio`

### 3. Start Ollama Server

In a terminal/PowerShell:
```powershell
ollama serve
```

This starts the Ollama API server on `http://localhost:11434`

## Usage

### Option 1: Terminal-Based Voice Assistant (Simple)

```powershell
python voice_weather_agent.py
```

This runs a pure voice-based interface in the terminal where you:
- Speak your question
- The AI speaks its thinking process
- The AI speaks the answer

**Say "exit" or "quit" to stop.**

### Option 2: Web-Based UI with Streamlit (Recommended)

```powershell
streamlit run streamlit_app.py
```

This opens a browser window at `http://localhost:8501` with:
- 🎤 Voice input button (record your question)
- 📝 Text input option
- 💬 Chat history with color-coded thinking steps
- 🔊 Auto voice output for responses
- ⚙️ Configuration panel

## How It Works

### Agentic Loop Architecture

The assistant uses a structured reasoning process:

1. **Plan** 🧠: The AI analyzes your query and plans the steps
2. **Action** 🛠️: The AI executes the appropriate tool (weather API, etc.)
3. **Observe** 👁️: The AI receives the tool output
4. **Output** 🤖: The AI formulates and speaks the final response

### Example Conversation

**You**: "What's the weather in New York?"

**Agent** 🧠: "The user wants weather information for New York. I should use the get_weather tool."

**Agent** 🛠️: `get_weather("New York")` → "The weather in New York is 15°C Partly cloudy"

**Agent** 🤖: "The weather in New York is currently 15 degrees Celsius and it's partly cloudy."

## Configuration

### Streamlit Settings (Web UI)

In the left sidebar you can configure:
- **Ollama URL**: Default is `http://localhost:11434`
- **Enable Voice Input/Output**: Toggle voice features
- **Auto-speak responses**: Automatically speak responses

### Terminal Settings

For the terminal version, edit `voice_weather_agent.py`:
```python
agent = VoiceWeatherAgent(ollama_base_url="http://localhost:11434")
```

## Troubleshooting

### "Ollama connection error"
- Make sure Ollama is running: `ollama serve`
- Check if port 11434 is accessible
- Verify correct URL in configuration

### "Model not found: qwen3:1.7b"
- Run `ollama pull qwen3:1.7b` to download
- Run `ollama list` to see available models

### "Microphone not working"
- Check System Settings → Privacy → Microphone permissions
- Try: `pip install --upgrade pyaudio`
- On Windows, install audio drivers from Device Manager

### "Google Speech Recognition fails"
- Ensure you have internet connection
- Try restarting your application
- Consider using offline speech recognition (advanced setup)

### "Text-to-speech not working"
- On Windows, check if speakers are connected
- Try: `python -m pyttsx3.test` to test TTS

## Advanced Usage

### Using Different Ollama Models

Edit the model name in the code:

```python
agent = VoiceWeatherAgent()
agent.model = "llama2:latest"  # or any other model
```

Common models:
- `qwen3:1.7b` - Lightweight (recommended)
- `qwen:14b` - Larger version
- `llama2:13b` - Meta's Llama 2
- `mistral:7b` - Mistral model

### Customizing System Prompt

Edit the `system_prompt` in both `voice_weather_agent.py` and `streamlit_app.py` to change the assistant's behavior.

### Adding New Tools

Add to the `available_tools` dictionary:

```python
self.available_tools = {
    "your_tool": {
        "fn": your_function,
        "description": "What your tool does"
    }
}
```

## Project Structure

```
ai-voice-assistant/
├── weather_agent_auto.py          # Original file (reference)
├── voice_weather_agent.py         # Terminal-based voice assistant
├── streamlit_app.py               # Web UI application
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## System Requirements

- **OS**: Windows, macOS, or Linux
- **RAM**: 4GB minimum (8GB recommended)
- **Disk**: 2GB free (for Ollama models)
- **CPU**: Multi-core processor recommended

## Performance Tips

1. **Model Size**: Qwen3 1.7B is lightweight for fast responses
2. **Ollama Settings**: Ensure sufficient GPU memory if using GPU
3. **Network**: Use wired connection for stable operation

## License

This project is provided as-is for educational and personal use.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify Ollama is running properly
3. Check internet connection for APIs
4. Review Python version compatibility

---

**Made with ❤️ for local AI**
