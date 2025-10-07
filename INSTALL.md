# Installation Guide - PDF to Image Converter

## Quick Setup (Recommended)

### For Windows Users:

1. **Download or clone this project** to your computer
2. **Open Command Prompt or PowerShell** in the project folder
3. **Run the setup script**:
   ```cmd
   setup.bat
   ```
4. **Wait for installation to complete** (this will download Poppler and set up everything)
5. **Run the application**:
   ```cmd
   run_app.bat
   ```

That's it! The setup script will:

- ✅ Create a virtual environment (`env` folder)
- ✅ Install all Python dependencies
- ✅ Download and configure Poppler for Windows
- ✅ Set up the run script with proper paths

## Manual Installation (Alternative)

If the automatic setup doesn't work, follow these steps:

### Step 1: Create Virtual Environment

```cmd
python -m venv env
env\Scripts\activate
```

### Step 2: Install Python Packages

```cmd
pip install -r requirements.txt
```

### Step 3: Install Poppler

#### Windows:

1. Download Poppler from: https://github.com/oschwartz10612/poppler-windows/releases/
2. Extract to a folder (e.g., `C:\poppler`)
3. Add the `bin` folder to your system PATH or set it temporarily:
   ```cmd
   set PATH=C:\poppler\Library\bin;%PATH%
   ```

#### macOS:

```bash
brew install poppler
```

#### Linux (Ubuntu/Debian):

```bash
sudo apt-get install poppler-utils
```

### Step 4: Run the Application

```cmd
streamlit run app.py
```

## Troubleshooting

### Common Issues:

1. **"Python is not installed"**:

   - Install Python from https://python.org
   - Make sure to check "Add Python to PATH" during installation

2. **"Unable to get page count. Is poppler installed and in PATH?"**:

   - Run `setup.bat` to automatically install Poppler
   - Or manually download and add Poppler to your PATH

3. **"Failed to download Poppler"**:

   - Check your internet connection
   - Try downloading manually from the GitHub link in the error message

4. **Virtual environment issues**:
   - Delete the `env` folder and run `setup.bat` again

### Verification:

To test if everything is working:

1. Run `run_app.bat`
2. Upload a small PDF file
3. Try converting it to PNG

If you see the conversion working, everything is set up correctly!

## What Gets Installed:

- **Virtual Environment**: Isolated Python environment in `env/` folder
- **Python Packages**:
  - `streamlit`: Web interface framework
  - `pdf2image`: PDF to image conversion
  - `Pillow`: Image processing
- **Poppler**: PDF rendering library (in `poppler/` folder)

## File Structure After Setup:

```
PDF_to_Image/
├── env/                    # Virtual environment
├── poppler/               # Poppler PDF library
├── app.py                 # Main application
├── requirements.txt       # Python dependencies
├── setup.bat             # Setup script
├── run_app.bat           # Run script (updated by setup)
├── README.md             # Documentation
└── INSTALL.md            # This file
```
