#!/usr/bin/env python3
"""
Test script to verify PDF to Image Converter setup
"""

import sys
import subprocess
import importlib.util

def test_python_packages():
    """Test if required Python packages are installed"""
    print("🔍 Testing Python packages...")
    
    required_packages = ['streamlit', 'pdf2image', 'PIL']
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'PIL':
                import PIL
                print(f"  ✅ {package} (Pillow) - OK")
            else:
                spec = importlib.util.find_spec(package)
                if spec is None:
                    missing_packages.append(package)
                    print(f"  ❌ {package} - NOT FOUND")
                else:
                    print(f"  ✅ {package} - OK")
        except ImportError:
            missing_packages.append(package)
            print(f"  ❌ {package} - IMPORT ERROR")
    
    return len(missing_packages) == 0, missing_packages

def test_poppler():
    """Test if Poppler is available"""
    print("\n🔍 Testing Poppler installation...")
    
    try:
        from pdf2image import convert_from_bytes
        
        # Create a minimal PDF for testing
        test_pdf_content = b"""%PDF-1.4
1 0 obj
<<
/Type /Catalog
/Pages 2 0 R
>>
endobj

2 0 obj
<<
/Type /Pages
/Kids [3 0 R]
/Count 1
>>
endobj

3 0 obj
<<
/Type /Page
/Parent 2 0 R
/MediaBox [0 0 612 792]
/Contents 4 0 R
>>
endobj

4 0 obj
<<
/Length 44
>>
stream
BT
/F1 12 Tf
100 700 Td
(Test PDF) Tj
ET
endstream
endobj

xref
0 5
0000000000 65535 f 
0000000009 00000 n 
0000000058 00000 n 
0000000115 00000 n 
0000000189 00000 n 
trailer
<<
/Size 5
/Root 1 0 R
>>
startxref
284
%%EOF"""
        
        # Try to convert the test PDF
        images = convert_from_bytes(test_pdf_content, dpi=72)
        if images:
            print("  ✅ Poppler - OK (PDF conversion successful)")
            return True
        else:
            print("  ❌ Poppler - PDF conversion failed")
            return False
            
    except Exception as e:
        print(f"  ❌ Poppler - ERROR: {str(e)}")
        return False

def test_streamlit():
    """Test if Streamlit can start"""
    print("\n🔍 Testing Streamlit...")
    
    try:
        import streamlit as st
        print("  ✅ Streamlit import - OK")
        
        # Test if streamlit command is available
        result = subprocess.run(['streamlit', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            version = result.stdout.strip()
            print(f"  ✅ Streamlit command - OK ({version})")
            return True
        else:
            print("  ❌ Streamlit command - FAILED")
            return False
            
    except Exception as e:
        print(f"  ❌ Streamlit - ERROR: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("🧪 PDF to Image Converter - Setup Test")
    print("=" * 50)
    
    # Test Python packages
    packages_ok, missing = test_python_packages()
    
    # Test Poppler
    poppler_ok = test_poppler()
    
    # Test Streamlit
    streamlit_ok = test_streamlit()
    
    # Summary
    print("\n📋 Test Summary:")
    print("=" * 30)
    
    if packages_ok:
        print("✅ Python packages: All installed")
    else:
        print(f"❌ Python packages: Missing {', '.join(missing)}")
        print("   Run: pip install -r requirements.txt")
    
    if poppler_ok:
        print("✅ Poppler: Working correctly")
    else:
        print("❌ Poppler: Not working")
        print("   Run setup.bat or install Poppler manually")
    
    if streamlit_ok:
        print("✅ Streamlit: Ready to run")
    else:
        print("❌ Streamlit: Not working")
    
    # Overall result
    all_ok = packages_ok and poppler_ok and streamlit_ok
    
    print("\n🎯 Overall Status:")
    if all_ok:
        print("✅ ALL TESTS PASSED! Your setup is ready.")
        print("   You can now run: streamlit run app.py")
        print("   Or use: run_app.bat")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print("   Try running setup.bat to fix installation issues.")
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
