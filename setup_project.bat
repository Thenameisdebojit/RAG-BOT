@echo off
echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Checking Ollama installation...

where ollama >nul 2>nul
if %errorlevel% neq 0 (
    echo Ollama is not installed.
    echo Please install Ollama from https://ollama.com/download
    pause
    exit
)

echo.
echo Pulling Mistral 7B model...
ollama pull mistral

echo.
echo Setup complete.
pause