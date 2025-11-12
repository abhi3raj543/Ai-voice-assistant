# 📎 Quick Reference Card

## Installation (First Time)

```powershell
# 1. Download and install Ollama
# Visit: https://ollama.ai

# 2. Pull the model
ollama pull qwen3:1.7b

# 3. Install Python packages
.\setup.bat

# Or manually:
pip install -r requirements.txt
```

## Running the App

### Web UI (Recommended)
```powershell
# Terminal 1: Start Ollama server
ollama serve

# Terminal 2: Start Streamlit app
streamlit run streamlit_app.py

# Browser opens automatically at http://localhost:8501
```

### Terminal Version
```powershell
# Terminal 1: Start Ollama server
ollama serve

# Terminal 2: Run voice assistant
python voice_weather_agent.py
```

### Using Interactive Menu
```powershell
.\startup.ps1
```

## Common Commands

```powershell
# List available models
ollama list

# Pull new model
ollama pull llama2:13b

# Remove model
ollama rm qwen3:1.7b

# Test Ollama connection
curl http://localhost:11434/api/tags

# Check Python version
python --version

# Install specific package
pip install streamlit==1.32.0

# Run tests (if any)
pytest tests/
```

## Configuration

### File: `config.json`
```json
{
  "ollama": {
    "base_url": "http://localhost:11434",
    "model": "qwen3:1.7b",
    "timeout": 30
  },
  "voice": {
    "enable_input": true,
    "enable_output": true,
    "tts_rate": 150
  }
}
```

## API Endpoints

| Service | Endpoint | Purpose |
|---------|----------|---------|
| Ollama | http://localhost:11434 | LLM API |
| Streamlit | http://localhost:8501 | Web UI |
| Weather | https://wttr.in/{city} | Weather data |

## Example Queries

```
"What's the weather in New York?"
"Tell me about the weather in Paris"
"Current temperature in Tokyo?"
"Open notepad"  (with run_command enabled)
"Weather in London and Berlin"
```

## Troubleshooting Quick Links

| Issue | Solution |
|-------|----------|
| Ollama not found | Install from ollama.ai |
| Connection refused | Run `ollama serve` |
| Model not found | Run `ollama pull qwen3:1.7b` |
| Microphone not working | Settings → Privacy → Microphone |
| No voice output | Check speakers, run `pyttsx3.test` |
| Port 8501 in use | Use `--server.port 8502` |
| ImportError | Run `pip install -r requirements.txt` |

## Performance Tips

1. **Close other apps** → More RAM for LLM
2. **Use wired internet** → Better speech recognition
3. **Use good microphone** → Clearer audio
4. **Larger model = slower** but better quality
5. **GPU accelerates** responses 5-10x

## System Requirements

- **Python**: 3.8+
- **RAM**: 4GB minimum (8GB recommended)
- **Disk**: 2-5GB free
- **Microphone**: Required
- **Speakers**: Required
- **Internet**: Partially required

## File Structure

```
ai-voice-assistant/
├── voice_weather_agent.py      ← Terminal app
├── streamlit_app.py            ← Web UI
├── config.json                 ← Settings
├── requirements.txt            ← Dependencies
├── setup.bat                   ← Windows setup
├── startup.ps1                 ← Interactive menu
├── README.md                   ← Full documentation
├── QUICKSTART.md               ← 5-minute setup
├── PROJECT_SUMMARY.md          ← Overview
├── ARCHITECTURE.md             ← System design
├── TROUBLESHOOTING.md          ← Help & FAQ
└── QUICK_REFERENCE.md          ← This file
```

## Voice Commands

**Microphone Recording**:
- Click 🎤 button or use `record_audio()`
- Speak clearly at normal pace
- Wait for transcription

**Voice Output**:
- Automatic in web UI if enabled
- Terminal version speaks responses
- Speed adjustable in config

## Keyboard Shortcuts (Streamlit)

| Key | Action |
|-----|--------|
| Ctrl+C | Stop app |
| R | Rerun app |
| C | Clear cache |

## Code Structure

### Main Classes

```python
# Terminal version
VoiceWeatherAgent()
  ├── get_weather(city)
  ├── run_command(cmd)
  ├── record_audio()
  ├── speak(text)
  ├── call_ollama(messages)
  └── process_query(query)

# Web version
StreamlitVoiceAgent()
  └── Same as above
```

### Tool System

```python
available_tools = {
    "get_weather": {...},
    "run_command": {...}
}
```

Add new tools by extending this dictionary.

## Common Error Messages

| Error | Meaning | Fix |
|-------|---------|-----|
| Connection refused | Ollama not running | `ollama serve` |
| Model not found | Model not downloaded | `ollama pull qwen3:1.7b` |
| No module | Package not installed | `pip install -r requirements.txt` |
| Timeout | LLM too slow | Close other apps |
| Rate limited | API limit reached | Wait 30 seconds |

## Environment Variables

```powershell
# Optional - for future extensions
set OLLAMA_BASE_URL=http://localhost:11434
set VOICE_RATE=150
set VOICE_ENABLED=true
```

## Docker (Optional Advanced)

```powershell
# Run Ollama in Docker
docker run -p 11434:11434 ollama/ollama:latest

# Run Streamlit in Docker
docker build -t voice-assistant .
docker run -p 8501:8501 voice-assistant
```

## Git Commands (if using version control)

```powershell
# Initialize repo
git init
git add .
git commit -m "Initial voice assistant"

# Push to GitHub
git remote add origin <repo-url>
git push -u origin main
```

## Performance Monitoring

```powershell
# Check CPU/RAM usage
Get-Process python | Format-Table ProcessName, WorkingSet, CPU

# Check disk space
Get-Volume

# Monitor Ollama
curl http://localhost:11434/api/tags
```

## Backup & Restore

```powershell
# Backup models
Copy-Item "C:\Users\<user>\.ollama\models" -Destination "D:\backup"

# Restore
Copy-Item "D:\backup\models" -Destination "C:\Users\<user>\.ollama"
```

## Advanced: GPU Setup

### NVIDIA GPU
```powershell
# Install CUDA
# Download from: https://developer.nvidia.com/cuda-downloads

# Ollama will auto-detect
ollama serve
```

### AMD GPU
```powershell
# Install ROCm
# Download from: https://rocmdocs.amd.com

# Set ROCm path
$env:HIP_VISIBLE_DEVICES=0
```

## Getting Help

**Documentation**:
- 📖 README.md - Full guide
- ⚡ QUICKSTART.md - 5-minute setup
- 📋 PROJECT_SUMMARY.md - Overview
- 🏗️ ARCHITECTURE.md - System design
- 🔧 TROUBLESHOOTING.md - Problem solving

**Community**:
- Ollama: https://github.com/ollama/ollama
- Streamlit: https://discuss.streamlit.io
- Stack Overflow: Tag [ollama] or [streamlit]

---

**Tip**: Bookmark this page for quick reference!

Last Updated: November 12, 2025
