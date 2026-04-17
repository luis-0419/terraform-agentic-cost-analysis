@echo off
REM Setup script for Windows users

echo.
echo 🚀 Setting up Terraform Agentic Cost Analysis (Windows)
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from: https://www.python.org
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Create virtual environment
if not exist "venv\" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

echo 📚 Installing dependencies...
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pip install -e .

echo.
echo 🔑 API Key Setup
echo ================================
echo Please set your LLM provider API key:
echo.
echo For Claude (Recommended):
echo   set CLAUDE_API_KEY=sk-ant-...
echo.
echo For GPT:
echo   set GPT_API_KEY=sk-...
echo.
echo For Gemini:
echo   set GEMINI_API_KEY=AIza...
echo.

echo.
echo 🧪 Testing installation...
python -m terraform_analyzer.cli --help >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Installation complete, but CLI test failed
) else (
    echo ✅ Installation successful!
)

echo.
echo 🎉 Setup complete!
echo.
echo Next steps:
echo 1. Set your API key: set CLAUDE_API_KEY=your-key
echo 2. Run analysis: terraform-analyzer analyze .\terraform
echo 3. View documentation: type docs\DOCUMENTATION.md
echo.
pause
