# 🚀 Quick Start Guide

Follow these steps to get your Voice Weather Assistant running in 5 minutes!

## Step 1: Install Ollama

1. Download from: https://ollama.ai
2. Install and run the application
3. Open PowerShell and pull the model:
   ```powershell
   ollama pull qwen3:1.7b
   ```

## Step 2: Run Setup Script

Double-click `setup.bat` or run in PowerShell:
```powershell
.\setup.bat
```

This will install all required Python packages.

## Step 3: Start Ollama Server

Open a PowerShell window and run:
```powershell
ollama serve
```

Keep this window open while using the assistant.

## Step 4: Launch the Application

### For Web UI (Recommended):
```powershell
streamlit run streamlit_app.py
```

Browser will open at: http://localhost:8501

### For Terminal Version:
```powershell
python voice_weather_agent.py
```

## What You Can Ask

Examples:
- "What's the weather in London?"
- "Tell me about Paris weather"
- "What's the current temperature in Tokyo?"
- "Open notepad" (command execution)

## Features

✅ Voice Input - Click microphone to speak
✅ Voice Output - Listen to AI responses
✅ Thinking Process - See how the AI reasons
✅ Web Interface - Beautiful UI
✅ Local Processing - No external APIs needed

## Troubleshooting

### Port Already in Use
If Streamlit says port 8501 is in use:
```powershell
streamlit run streamlit_app.py --server.port 8502
```

### Microphone Not Detected
- Check Windows Settings → Privacy → Microphone
- Try different USB audio devices
- Restart the application

### Ollama Connection Error
- Verify `ollama serve` is running
- Check firewall settings
- Default URL is: http://localhost:11434

## Performance

- First response: ~5-10 seconds (model loading)
- Subsequent responses: ~2-5 seconds
- Depends on CPU/GPU performance

## Tips

1. Use a good quality microphone for better voice recognition
2. Speak clearly and at normal pace
3. For better performance, close other applications
4. Keep Ollama server running in the background

---

Enjoy your Voice Weather Assistant! 🎉
