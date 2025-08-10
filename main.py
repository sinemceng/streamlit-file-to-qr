import streamlit as st
import qrcode
from io import BytesIO

st.title("QR Code Generator")

uploaded_file = st.file_uploader("Upload a file (txt, png, pdf)", type=["txt", "png", "pdf"])
data = ""
if uploaded_file is not None:
    file_type = uploaded_file.type
    if file_type == "text/plain":
        data = uploaded_file.read().decode("utf-8")
        st.write("Text file content to encode:")
        st.write(data)
    elif file_type == "image/png":
        st.write("PNG file uploaded - cannot extract text, using file name as data")
        data = uploaded_file.name
    elif file_type == "application/pdf":
        st.write("PDF file uploaded - cannot extract text, using file name as data")
        data = uploaded_file.name
    else:
        st.warning("Unsupported file type")
else:
    data = st.text_input("Or enter data manually")

if data.strip():
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=7,
        border=5
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")


    buf = BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()

    col1, col2 = st.columns([2, 1])

    with col1:
        st.image(byte_im, caption="QR Code",use_container_width=False)

    with col2:
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.write("")
        st.download_button(
            label="Download QR Code",
            data=byte_im,
            file_name="qr_code.png",
            mime="image/png"
        )
