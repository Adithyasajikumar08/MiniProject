@echo off
echo PhishHunt Windows Installation Script
echo =====================================
echo.

echo Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo.
echo Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing minimal requirements...
pip install -r requirements-minimal.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install requirements
    echo Trying alternative installation...
    pip install Flask requests tldextract python-whois cryptography python-dateutil pytz
)

echo.
echo Testing installation...
python run.py --test
if %errorlevel% neq 0 (
    echo WARNING: Some tests failed, but core functionality should work
)

echo.
echo Installation completed!
echo.
echo To use PhishHunt:
echo 1. Activate the virtual environment: venv\Scripts\activate.bat
echo 2. Run web interface: python run.py --web
echo 3. Or analyze a URL: python run.py --url https://example.com
echo.
pause

