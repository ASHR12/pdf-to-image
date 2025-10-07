@echo off
echo Starting PDF to Image Converter...
echo.
:: Set Poppler path
set "PATH=D:\Code\PDF_to_Image\poppler\poppler-23.11.0\Library\bin;%PATH%"

:: Activate virtual environment
call "D:\Code\PDF_to_Image\env\Scripts\activate.bat"

:: Start the application
echo Opening PDF to Image Converter in your browser...
streamlit run app.py

pause
