@echo off

echo Starting Ollama server...
start "" ollama serve

timeout /t 3 >nul

echo Running Streamlit app...
python -m streamlit run app.py

pause