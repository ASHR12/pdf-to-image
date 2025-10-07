import streamlit as st
import pdf2image
from PIL import Image
import io
import zipfile
import os
from pathlib import Path

def convert_pdf_to_images(pdf_file, output_format="PNG", dpi=200):
    """
    Convert PDF to images using pdf2image
    
    Args:
        pdf_file: Uploaded PDF file
        output_format: Output format (PNG or JPEG)
        dpi: Resolution for conversion
    
    Returns:
        List of PIL Image objects
    """
    try:
        # Convert PDF to images
        images = pdf2image.convert_from_bytes(
            pdf_file.read(),
            dpi=dpi,
            fmt=output_format.lower()
        )
        return images
    except Exception as e:
        st.error(f"Error converting PDF: {str(e)}")
        return None

def create_download_zip(images, output_format, pdf_filename):
    """
    Create a ZIP file containing all converted images
    
    Args:
        images: List of PIL Image objects
        output_format: Output format (PNG or JPEG)
        pdf_filename: Original PDF filename for naming
    
    Returns:
        BytesIO object containing the ZIP file
    """
    zip_buffer = io.BytesIO()
    
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        for i, image in enumerate(images):
            # Create image buffer
            img_buffer = io.BytesIO()
            
            # Save image to buffer
            if output_format.upper() == "JPEG":
                # Convert RGBA to RGB for JPEG
                if image.mode == "RGBA":
                    image = image.convert("RGB")
                image.save(img_buffer, format="JPEG", quality=95)
                extension = "jpg"
            else:
                image.save(img_buffer, format="PNG")
                extension = "png"
            
            # Add image to ZIP
            base_name = Path(pdf_filename).stem
            img_filename = f"{base_name}_page_{i+1:03d}.{extension}"
            zip_file.writestr(img_filename, img_buffer.getvalue())
    
    zip_buffer.seek(0)
    return zip_buffer

def main():
    st.set_page_config(
        page_title="PDF to Image Converter",
        page_icon="📄",
        layout="wide"
    )
    
    st.title("📄 PDF to Image Converter")
    st.markdown("Convert your PDF files to PNG or JPEG images with ease!")
    
    # Sidebar for settings
    st.sidebar.header("⚙️ Conversion Settings")
    
    # Output format selection
    output_format = st.sidebar.selectbox(
        "Select Output Format",
        ["PNG", "JPEG"],
        help="Choose the output image format"
    )
    
    # DPI selection
    dpi = st.sidebar.slider(
        "Image Quality (DPI)",
        min_value=72,
        max_value=300,
        value=200,
        step=25,
        help="Higher DPI means better quality but larger file size"
    )
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📤 Upload PDF")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Choose a PDF file",
            type="pdf",
            help="Upload a PDF file to convert to images"
        )
        
        if uploaded_file is not None:
            st.success(f"✅ File uploaded: {uploaded_file.name}")
            st.info(f"File size: {uploaded_file.size / 1024 / 1024:.2f} MB")
            
            # Convert button
            if st.button("🔄 Convert to Images", type="primary"):
                with st.spinner("Converting PDF to images..."):
                    images = convert_pdf_to_images(uploaded_file, output_format, dpi)
                    
                    if images:
                        st.session_state.converted_images = images
                        st.session_state.output_format = output_format
                        st.session_state.pdf_filename = uploaded_file.name
                        st.success(f"✅ Successfully converted {len(images)} page(s)!")
    
    with col2:
        st.header("📥 Download Results")
        
        if hasattr(st.session_state, 'converted_images') and st.session_state.converted_images:
            images = st.session_state.converted_images
            output_format = st.session_state.output_format
            pdf_filename = st.session_state.pdf_filename
            
            st.info(f"📊 {len(images)} image(s) ready for download")
            
            # Preview first page
            st.subheader("🔍 Preview (First Page)")
            preview_image = images[0]
            # Resize for preview
            preview_width = 300
            preview_height = int(preview_image.height * (preview_width / preview_image.width))
            preview_resized = preview_image.resize((preview_width, preview_height))
            st.image(preview_resized, caption="Page 1 Preview")
            
            # Download options
            st.subheader("💾 Download Options")
            
            # Individual page downloads
            if len(images) == 1:
                # Single image download
                img_buffer = io.BytesIO()
                if output_format.upper() == "JPEG":
                    if images[0].mode == "RGBA":
                        images[0] = images[0].convert("RGB")
                    images[0].save(img_buffer, format="JPEG", quality=95)
                    extension = "jpg"
                else:
                    images[0].save(img_buffer, format="PNG")
                    extension = "png"
                
                base_name = Path(pdf_filename).stem
                filename = f"{base_name}.{extension}"
                
                st.download_button(
                    label=f"📄 Download {output_format}",
                    data=img_buffer.getvalue(),
                    file_name=filename,
                    mime=f"image/{extension}"
                )
            else:
                # Multiple images - offer ZIP download
                zip_buffer = create_download_zip(images, output_format, pdf_filename)
                base_name = Path(pdf_filename).stem
                zip_filename = f"{base_name}_images.zip"
                
                st.download_button(
                    label=f"📦 Download All as ZIP ({len(images)} images)",
                    data=zip_buffer.getvalue(),
                    file_name=zip_filename,
                    mime="application/zip"
                )
                
                # Individual page selection
                with st.expander("📄 Download Individual Pages"):
                    selected_pages = st.multiselect(
                        "Select pages to download:",
                        options=list(range(1, len(images) + 1)),
                        format_func=lambda x: f"Page {x}"
                    )
                    
                    if selected_pages:
                        selected_images = [images[i-1] for i in selected_pages]
                        selected_zip = create_download_zip(selected_images, output_format, f"{Path(pdf_filename).stem}_selected")
                        
                        st.download_button(
                            label=f"📦 Download Selected Pages ({len(selected_pages)} images)",
                            data=selected_zip.getvalue(),
                            file_name=f"{Path(pdf_filename).stem}_selected_pages.zip",
                            mime="application/zip"
                        )
        else:
            st.info("👆 Upload and convert a PDF file to see download options")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>Built with ❤️ using Streamlit | Supports PDF to PNG/JPEG conversion</p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
