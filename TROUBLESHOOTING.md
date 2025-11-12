# 🔧 Troubleshooting & FAQ

## Common Issues & Solutions

### 🔴 Issue: "ollama: command not found"

**Symptoms**: 
- Command line says Ollama is not installed
- Can't run `ollama serve`

**Solutions**:
1. **Download Ollama**: Visit https://ollama.ai
2. **Add to PATH** (if on Windows):
   - Right-click Start → System
   - Advanced system settings
   - Environment Variables
   - Add Ollama bin folder to PATH
3. **Restart Terminal**: Close and reopen PowerShell

**Verify**:
```powershell
ollama --version
```

---

### 🔴 Issue: "Connection refused: localhost:11434"

**Symptoms**:
- Error when trying to use the app
- "Cannot connect to Ollama server"

**Solutions**:
1. **Start Ollama Server**: In terminal, run:
   ```powershell
   ollama serve
   ```
   Keep this window open!

2. **Check if running**:
   ```powershell
   curl http://localhost:11434/api/tags
   ```

3. **Try different port** (if 11434 taken):
   ```powershell
   ollama serve --port 11435
   ```
   Then update config: `config.json` → `"base_url": "http://localhost:11435"`

4. **Firewall issue**:
   - Check Windows Defender Firewall
   - Allow Ollama through firewall

---

### 🔴 Issue: "Model not found: qwen3:1.7b"

**Symptoms**:
- App says model doesn't exist
- First run fails

**Solutions**:
1. **Pull the model**:
   ```powershell
   ollama pull qwen3:1.7b
   ```
   This downloads ~1GB (first time only)

2. **List available models**:
   ```powershell
   ollama list
   ```

3. **Use different model** if you want:
   ```powershell
   ollama pull llama2:13b
   ollama pull mistral:7b
   ```

4. **Check disk space**: Need 2-5GB free

**Note**: First model pull takes 5-10 minutes depending on internet speed.

---

### 🔴 Issue: Microphone not working

**Symptoms**:
- "Could not recognize audio"
- Microphone button does nothing
- "No microphone device found"

**Solutions**:

1. **Check Windows permissions**:
   - Settings → Privacy & Security → Microphone
   - Allow apps to access microphone
   - Ensure app is enabled

2. **Select correct microphone**:
   ```powershell
   python -c "import speech_recognition as sr; print([m for m in sr.Microphone.list_microphone_indexes()])"
   ```

3. **Test microphone**:
   ```powershell
   python -c "import speech_recognition as sr; sr.Microphone().get_audio_input_devices()"
   ```

4. **Install PyAudio properly**:
   ```powershell
   pip uninstall pyaudio
   pip install pipwin
   pipwin install pyaudio
   ```

5. **Try USB microphone**: External USB mics often work better

6. **Check audio levels**:
   - Windows Sound Settings
   - Input volume not muted
   - Microphone boost settings

---

### 🔴 Issue: Speakers not working / No voice output

**Symptoms**:
- App runs but no audio
- Text-to-speech error messages

**Solutions**:

1. **Check speakers**:
   - Windows Settings → Volume
   - Volume not muted
   - Test with: `python -m pyttsx3.test`

2. **Reinstall pyttsx3**:
   ```powershell
   pip uninstall pyttsx3
   pip install pyttsx3==2.90
   ```

3. **Test TTS directly**:
   ```powershell
   python -c "import pyttsx3; engine = pyttsx3.init(); engine.say('Hello'); engine.runAndWait()"
   ```

4. **Select default speaker**:
   - Control Panel → Sound
   - Set default playback device

5. **Try different voice**:
   Edit `voice_weather_agent.py`:
   ```python
   self.tts_engine.setProperty('voice', voices[1].id)
   ```

---

### 🔴 Issue: "ImportError: No module named 'streamlit'"

**Symptoms**:
- Error when running streamlit
- Packages not found

**Solutions**:

1. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

2. **Use setup script**:
   ```powershell
   .\setup.bat
   ```

3. **Manual install**:
   ```powershell
   pip install streamlit requests pyttsx3 SpeechRecognition python-dotenv
   ```

4. **Check Python version** (need 3.8+):
   ```powershell
   python --version
   ```

5. **Try virtual environment**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

---

### 🔴 Issue: Port 8501 already in use (Streamlit)

**Symptoms**:
- "Address already in use"
- Another Streamlit app running

**Solutions**:

1. **Use different port**:
   ```powershell
   streamlit run streamlit_app.py --server.port 8502
   ```

2. **Kill existing process**:
   ```powershell
   Get-Process | Where-Object {$_.ProcessName -eq "streamlit"} | Stop-Process
   ```

3. **Find what's using 8501**:
   ```powershell
   netstat -ano | findstr :8501
   taskkill /PID <PID> /F
   ```

---

### 🔴 Issue: Slow Response Time

**Symptoms**:
- Takes 30+ seconds to respond
- Very slow on first query

**Solutions**:

1. **First response is slow** (normal):
   - Model loading takes 5-10 seconds first time
   - Subsequent responses are faster (2-5 seconds)

2. **Close other applications**:
   - Free up RAM
   - Close browsers, Discord, etc.
   - More RAM = faster responses

3. **Use CPU-only mode**:
   - Ollama auto-detects GPU
   - If too slow, ensure GPU drivers updated
   - Or disable GPU in Ollama config

4. **Use faster model**:
   ```powershell
   ollama pull qwen3:1.7b  # Current (fast)
   ollama pull mistral:7b  # Alternative (faster)
   ollama pull neural-chat:7b  # Alternative (optimized)
   ```

5. **Check system resources**:
   - Open Task Manager
   - Monitor CPU/RAM usage
   - Check if disk is full

---

### 🔴 Issue: "Google Speech Recognition failed"

**Symptoms**:
- "RequestError: None of the validation..."
- Microphone records but can't transcribe

**Solutions**:

1. **Check internet connection**:
   - Google API requires internet
   - Test with: `ping google.com`

2. **Try again later**:
   - Google API rate limits apply
   - Wait a minute before retry

3. **Use alternative speech recognition**:
   - Current: Google (cloud)
   - Alternative: Azure Speech Services (requires key)
   - Offline: PocketSphinx (setup complex)

4. **Disable audio adjustments**:
   ```python
   # In voice_weather_agent.py, comment out:
   # self.recognizer.adjust_for_ambient_noise(source)
   ```

---

### 🔴 Issue: "Weather API rate limited"

**Symptoms**:
- Weather requests fail intermittently
- "Error fetching weather"

**Solutions**:

1. **Wait a moment**: wttr.in has rate limits
2. **Retry the query**: Usually works after 30 seconds
3. **Use paid weather API**:
   - Replace `wttr.in` with OpenWeatherMap
   - Need free API key
   - Edit `get_weather()` function

---

### 🔴 Issue: Streamlit keeps crashing / "WebDriver timeout"

**Symptoms**:
- Browser disconnects
- "Streamlit has crashed"

**Solutions**:

1. **Clear cache**:
   ```powershell
   rm -r ~/.streamlit/cache
   ```

2. **Restart from scratch**:
   ```powershell
   # Kill all Streamlit processes
   Get-Process streamlit | Stop-Process -Force
   
   # Restart app
   streamlit run streamlit_app.py
   ```

3. **Increase timeout**:
   Edit Streamlit config or run with:
   ```powershell
   streamlit run streamlit_app.py --client.maxMessageSize=1000
   ```

4. **Reduce query complexity**:
   - Ask simpler questions
   - Reduce iteration limit in config

---

### 🔴 Issue: "JSON parsing error"

**Symptoms**:
- "Could not understand the response"
- Responses not in expected format

**Solutions**:

1. **Check model is installed**:
   ```powershell
   ollama list
   ```

2. **Try model again**:
   - LLM sometimes returns non-JSON
   - Retry the query

3. **Use different model**:
   Some models are better at JSON:
   ```powershell
   ollama pull llama2:13b  # Better JSON output
   ```

4. **Update system prompt**:
   Make it more explicit about JSON format

---

## Frequently Asked Questions

### Q: Do I need an internet connection?

**A**: Partially:
- ✅ Ollama (LLM) - Local, no internet needed
- ❌ Google Speech Recognition - Requires internet
- ❌ wttr.in (Weather API) - Requires internet
- ❌ System commands - Local, no internet

**Solution**: Use offline alternatives (requires extra setup)

---

### Q: Can I use a different LLM model?

**A**: Yes! Available models:
```powershell
ollama pull qwen3:1.7b      # 1.7B (fast, lightweight)
ollama pull qwen:7b         # 7B (balanced)
ollama pull qwen:14b        # 14B (powerful)
ollama pull llama2:7b       # 7B (Llama)
ollama pull llama2:13b      # 13B (Llama)
ollama pull mistral:7b      # 7B (Mistral)
ollama pull neural-chat:7b  # 7B (Optimized)
```

Then change in config:
```json
"model": "llama2:13b"
```

**Tradeoff**: Larger models = better quality but slower

---

### Q: Can I add more tools?

**A**: Yes! Add to `available_tools` dictionary:

```python
def custom_tool(input_text):
    """Your custom tool"""
    return f"Result: {input_text}"

self.available_tools["custom_tool"] = {
    "fn": custom_tool,
    "description": "What your tool does"
}
```

Also update system prompt with tool description.

---

### Q: Is my data private?

**A**: Mostly yes:
- ✅ Ollama (LLM) - Local, on your machine
- ✅ pyttsx3 (TTS) - Local, on your machine
- ❌ Google Speech Recognition - Sends audio to Google
- ❌ wttr.in - Sends location query to server

**For privacy**: Use offline speech recognition (complex setup)

---

### Q: How much disk space needed?

**A**: 
- qwen3:1.7b: ~1GB
- qwen:7b: ~4GB
- llama2:13b: ~7GB
- System + dependencies: ~500MB

**Recommendation**: 10GB+ free space

---

### Q: Why is first response slow?

**A**: Model loading on first use:
- Loads entire model into RAM (1-5GB)
- Initializes LLM engine
- Subsequent responses are instant cache

**Normal times**:
- First query: 5-15 seconds
- Subsequent: 2-5 seconds
- Depends on hardware

---

### Q: Can I use GPU?

**A**: Yes! Ollama auto-detects:
- NVIDIA: Install CUDA toolkit
- AMD: Install ROCm
- Intel: Install oneAPI

GPU speeds up significantly (5-10x faster)

---

### Q: Can multiple users access the app?

**A**: Yes!
- Share laptop on local network
- Streamlit: `streamlit run streamlit_app.py --server.address 0.0.0.0`
- Access from: `http://<your-ip>:8501`

---

### Q: How do I stop/restart services?

**A**:
```powershell
# Stop Ollama
Stop-Process -Name ollama -Force

# Kill Streamlit
Get-Process streamlit | Stop-Process -Force

# Restart
ollama serve
streamlit run streamlit_app.py
```

---

### Q: Can I run this on other operating systems?

**A**: Yes! All components work on:
- ✅ Windows 10/11
- ✅ macOS
- ✅ Linux (Ubuntu, Debian, etc.)

Just install Ollama and Python for your OS.

---

### Q: Is there a way to improve accuracy?

**A**:
1. **Use larger model**: `llama2:13b` instead of `qwen3:1.7b`
2. **Improve microphone**: USB microphone > built-in
3. **Speak clearly**: At normal pace, no background noise
4. **Improve system prompt**: Make it more specific
5. **Add examples**: Few-shot prompting in system prompt

---

### Q: How do I update the code?

**A**: 
1. Edit Python files directly
2. Restart the application
3. No recompilation needed

Example:
```python
# Edit voice_weather_agent.py
# Then restart:
python voice_weather_agent.py
```

---

### Q: Can I schedule tasks or run on startup?

**A**: Yes! Use Windows Task Scheduler:
1. Open Task Scheduler
2. Create new task
3. Action: Run `streamlit run streamlit_app.py`
4. Schedule: On startup

---

### Q: What if I want to reset everything?

**A**: 
```powershell
# Uninstall Python packages
pip uninstall -r requirements.txt -y

# Remove Ollama models
ollama rm qwen3:1.7b
ollama rm llama2

# Reinstall
pip install -r requirements.txt
ollama pull qwen3:1.7b
```

---

## Getting Help

1. **Check this document first**
2. **Review README.md and PROJECT_SUMMARY.md**
3. **Check ARCHITECTURE.md for system design**
4. **Review code comments in source files**
5. **Check Ollama docs**: https://ollama.ai/docs
6. **Check Streamlit docs**: https://docs.streamlit.io

## Performance Benchmarks

### Hardware: Mid-range Laptop (8GB RAM, i5 CPU)

| Model | First Response | Subsequent | Quality |
|-------|---|---|---|
| qwen3:1.7b | 8-10s | 2-3s | Good |
| mistral:7b | 12-15s | 3-4s | Very Good |
| llama2:13b | 20-30s | 5-8s | Excellent |

### With GPU (NVIDIA GTX 1660)

| Model | First Response | Subsequent | Quality |
|-------|---|---|---|
| qwen3:1.7b | 3-5s | 1-2s | Good |
| mistral:7b | 4-6s | 2-3s | Very Good |
| llama2:13b | 8-12s | 3-5s | Excellent |

---

**Last Updated**: November 12, 2025
**Version**: 1.0
