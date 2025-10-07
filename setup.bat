@echo off
echo ========================================
echo PDF to Image Converter - Setup Script
echo ========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python from https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo ✓ Python found
echo.

:: Create virtual environment
echo Creating virtual environment...
if exist "env" (
    echo Virtual environment already exists. Removing old one...
    rmdir /s /q env
)

python -m venv env
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo ✓ Virtual environment created
echo.

:: Activate virtual environment
echo Activating virtual environment...
call env\Scripts\activate.bat

:: Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

:: Install Python packages
echo Installing Python packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install Python packages
    pause
    exit /b 1
)

echo ✓ Python packages installed
echo.

:: Download and setup Poppler
echo Setting up Poppler (PDF processing library)...

:: Create poppler directory
if not exist "poppler" mkdir poppler

:: Check if poppler is already downloaded
if exist "poppler\poppler-23.11.0" (
    echo Poppler already exists, skipping download...
    goto :setup_path
)

echo Downloading Poppler for Windows...
echo This may take a few minutes...

:: Download Poppler using PowerShell
powershell -Command "& {[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -Uri 'https://github.com/oschwartz10612/poppler-windows/releases/download/v23.11.0-0/Release-23.11.0-0.zip' -OutFile 'poppler\poppler.zip'}"

if not exist "poppler\poppler.zip" (
    echo ERROR: Failed to download Poppler
    echo Please download manually from: https://github.com/oschwartz10612/poppler-windows/releases/
    pause
    exit /b 1
)

echo Extracting Poppler...
powershell -Command "Expand-Archive -Path 'poppler\poppler.zip' -DestinationPath 'poppler\' -Force"

:: Clean up zip file
del "poppler\poppler.zip"

echo ✓ Poppler downloaded and extracted

:setup_path
:: Get current directory
set "CURRENT_DIR=%CD%"
set "POPPLER_PATH=%CURRENT_DIR%\poppler\poppler-23.11.0\Library\bin"

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Virtual environment created in: %CURRENT_DIR%\env
echo Poppler installed in: %POPPLER_PATH%
echo.
echo IMPORTANT: Poppler path has been set for this session.
echo To run the app in the future, use: run_app.bat
echo.

:: Create a batch file to run the app with proper environment
echo Creating run_app.bat with proper environment setup...

(
echo @echo off
echo echo Starting PDF to Image Converter...
echo echo.
echo :: Set Poppler path
echo set "PATH=%POPPLER_PATH%;%%PATH%%"
echo.
echo :: Activate virtual environment
echo call "%CURRENT_DIR%\env\Scripts\activate.bat"
echo.
echo :: Start the application
echo echo Opening PDF to Image Converter in your browser...
echo streamlit run app.py
echo.
echo pause
) > run_app.bat

echo ✓ run_app.bat updated with proper environment setup
echo.
echo You can now run the application by double-clicking run_app.bat
echo or by running: run_app.bat
echo.
pause
