@echo off
REM Setup script for Voice Weather Assistant on Windows

echo.
echo ===============================================
echo Voice Weather Assistant - Setup Script
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [OK] Python is installed
python --version
echo.

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip is not available
    pause
    exit /b 1
)

echo [OK] pip is available
echo.

REM Install requirements
echo Installing Python packages from requirements.txt...
echo This may take a few minutes...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [WARNING] Some packages failed to install
    echo This might be due to PyAudio on Windows
    echo Attempting alternative installation...
    echo.
    
    pip install streamlit requests pyttsx3 SpeechRecognition python-dotenv
    
    echo.
    echo [NOTE] PyAudio installation failed. Installing pipwin to get pre-built wheels...
    pip install pipwin
    pipwin install pyaudio
)

echo.
echo ===============================================
echo Installation Complete!
echo ===============================================
echo.
echo Next steps:
echo.
echo 1. Start Ollama server (in a separate terminal):
echo    ollama serve
echo.
echo 2. Pull the Qwen3 model (first time only):
echo    ollama pull qwen3:1.7b
echo.
echo 3. Run the web UI:
echo    streamlit run streamlit_app.py
echo.
echo 4. Or run the terminal version:
echo    python voice_weather_agent.py
echo.
echo For more information, see README.md
echo.
pause
