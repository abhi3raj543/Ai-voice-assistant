# Voice Weather Assistant - Startup Script for Windows PowerShell

Write-Host "================================" -ForegroundColor Cyan
Write-Host "Voice Weather Assistant" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "[*] Checking Python installation..." -ForegroundColor Yellow
$pythonCheck = python --version 2>&1
if ($pythonCheck -match "Python") {
    Write-Host "[OK] Python found: $pythonCheck" -ForegroundColor Green
} else {
    Write-Host "[ERROR] Python not found" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Menu
Write-Host "Select an option:" -ForegroundColor Cyan
Write-Host "1. Start Ollama server (required)"
Write-Host "2. Launch Streamlit Web UI (recommended)"
Write-Host "3. Launch Terminal Voice Assistant"
Write-Host "4. Pull Qwen3 model (first time setup)"
Write-Host "5. Install dependencies"
Write-Host "6. Exit"
Write-Host ""

$choice = Read-Host "Enter your choice (1-6)"

switch ($choice) {
    "1" {
        Write-Host ""
        Write-Host "Starting Ollama server..." -ForegroundColor Yellow
        Write-Host "This will run in the background" -ForegroundColor Yellow
        Write-Host ""
        
        # Check if ollama is installed
        $ollamaCheck = ollama --version 2>&1
        if ($ollamaCheck) {
            Write-Host "Starting: ollama serve" -ForegroundColor Green
            Start-Process ollama -ArgumentList "serve"
            Start-Sleep -Seconds 3
            Write-Host "[OK] Ollama server started" -ForegroundColor Green
            Write-Host "Access at: http://localhost:11434" -ForegroundColor Green
            Write-Host ""
            Write-Host "Keep this running and open another PowerShell window to launch the app" -ForegroundColor Cyan
            Write-Host "Press Ctrl+C to stop Ollama" -ForegroundColor Yellow
            
            # Keep window open
            Read-Host "Press Enter to return to menu"
        } else {
            Write-Host "[ERROR] Ollama not found" -ForegroundColor Red
            Write-Host "Download from: https://ollama.ai" -ForegroundColor Yellow
            Read-Host "Press Enter to continue"
        }
    }
    
    "2" {
        Write-Host ""
        Write-Host "Checking Ollama connection..." -ForegroundColor Yellow
        try {
            $response = Invoke-WebRequest -Uri "http://localhost:11434/api/tags" -TimeoutSec 2 -ErrorAction Stop
            Write-Host "[OK] Ollama is running" -ForegroundColor Green
            Write-Host ""
            Write-Host "Launching Streamlit Web UI..." -ForegroundColor Yellow
            Write-Host "Browser will open at: http://localhost:8501" -ForegroundColor Cyan
            Write-Host ""
            
            Start-Process "http://localhost:8501"
            Start-Sleep -Seconds 2
            
            & streamlit run streamlit_app.py
        } catch {
            Write-Host "[ERROR] Ollama is not running" -ForegroundColor Red
            Write-Host "Please start Ollama first using option 1" -ForegroundColor Yellow
            Read-Host "Press Enter to continue"
        }
    }
    
    "3" {
        Write-Host ""
        Write-Host "Checking Ollama connection..." -ForegroundColor Yellow
        try {
            $response = Invoke-WebRequest -Uri "http://localhost:11434/api/tags" -TimeoutSec 2 -ErrorAction Stop
            Write-Host "[OK] Ollama is running" -ForegroundColor Green
            Write-Host ""
            Write-Host "Launching Terminal Voice Assistant..." -ForegroundColor Yellow
            Write-Host "Speak 'exit' or 'quit' to stop" -ForegroundColor Cyan
            Write-Host ""
            
            & python voice_weather_agent.py
        } catch {
            Write-Host "[ERROR] Ollama is not running" -ForegroundColor Red
            Write-Host "Please start Ollama first using option 1" -ForegroundColor Yellow
            Read-Host "Press Enter to continue"
        }
    }
    
    "4" {
        Write-Host ""
        Write-Host "Pulling Qwen3 1.7B model..." -ForegroundColor Yellow
        Write-Host "This may take a few minutes..." -ForegroundColor Yellow
        Write-Host ""
        
        & ollama pull qwen3:1.7b
        
        Write-Host ""
        Write-Host "[OK] Model pulled successfully" -ForegroundColor Green
        Read-Host "Press Enter to continue"
    }
    
    "5" {
        Write-Host ""
        Write-Host "Installing dependencies..." -ForegroundColor Yellow
        Write-Host "This may take a few minutes..." -ForegroundColor Yellow
        Write-Host ""
        
        & pip install -r requirements.txt
        
        Write-Host ""
        Write-Host "[OK] Dependencies installed" -ForegroundColor Green
        Read-Host "Press Enter to continue"
    }
    
    "6" {
        Write-Host ""
        Write-Host "Goodbye!" -ForegroundColor Green
        exit 0
    }
    
    default {
        Write-Host "Invalid choice. Please try again." -ForegroundColor Red
        Read-Host "Press Enter to continue"
    }
}

# Recursively call script for menu loop
& $PSScriptRoot\startup.ps1
