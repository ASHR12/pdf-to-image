# PDF to Image Converter

A simple and user-friendly Python application that converts PDF files to PNG or JPEG images with a web-based interface. This is for testing.

## Features

- 📄 **PDF Upload**: Easy drag-and-drop or click-to-upload PDF files
- 🖼️ **Multiple Formats**: Convert to PNG or JPEG format
- ⚙️ **Quality Control**: Adjustable DPI settings (72-300 DPI)
- 📥 **Flexible Downloads**:
  - Single image download for single-page PDFs
  - ZIP download for multi-page PDFs
  - Individual page selection and download
- 🔍 **Preview**: See a preview of the first converted page
- 🎨 **Modern UI**: Clean and intuitive Streamlit interface

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Windows Users

You'll need to install Poppler for Windows:

1. Download Poppler for Windows from: https://github.com/oschwartz10612/poppler-windows/releases/
2. Extract the downloaded file
3. Add the `bin` folder to your system PATH

### macOS Users

```bash
brew install poppler
```

### Linux Users

```bash
# Ubuntu/Debian
sudo apt-get install poppler-utils

# CentOS/RHEL
sudo yum install poppler-utils
```

### Install Python Dependencies

1. Clone or download this repository
2. Navigate to the project directory
3. Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

1. **Start the application**:

   ```bash
   streamlit run app.py
   ```

2. **Open your browser**: The application will automatically open in your default browser, typically at `http://localhost:8501`

3. **Convert your PDF**:

   - Upload a PDF file using the file uploader
   - Choose your preferred output format (PNG or JPEG)
   - Adjust the DPI quality setting if needed
   - Click "Convert to Images"

4. **Download your images**:
   - For single-page PDFs: Download the image directly
   - For multi-page PDFs: Download all pages as a ZIP file
   - Use the "Download Individual Pages" option to select specific pages

## Configuration Options

- **Output Format**: Choose between PNG (lossless) or JPEG (smaller file size)
- **DPI Quality**: Range from 72 (web quality) to 300 (print quality)
  - 72 DPI: Smallest file size, suitable for web viewing
  - 150 DPI: Good balance between quality and file size
  - 200 DPI: High quality (default)
  - 300 DPI: Print quality, largest file size

## File Structure

```
PDF_to_Image/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Dependencies

- **streamlit**: Web application framework
- **pdf2image**: PDF to image conversion library
- **Pillow (PIL)**: Image processing library
- **poppler-utils**: PDF rendering library (system dependency)

## Troubleshooting

### Common Issues

1. **"poppler not found" error**:

   - Make sure Poppler is installed and added to your system PATH
   - Restart your terminal/command prompt after installation

2. **Memory issues with large PDFs**:

   - Try reducing the DPI setting
   - Process smaller PDFs or individual pages

3. **Slow conversion**:
   - Lower DPI settings will speed up conversion
   - Large PDFs naturally take more time to process

### Error Messages

- **"Error converting PDF"**: Usually indicates a corrupted PDF or missing Poppler installation
- **File upload issues**: Check that the file is a valid PDF and not corrupted

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this application.

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions, please check the troubleshooting section above or create an issue in the project repository.
