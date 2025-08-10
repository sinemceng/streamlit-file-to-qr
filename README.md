#  Streamlit File to QR Code Generator

This is a simple **web application** built with Streamlit that allows you to upload a file (TXT, PNG, PDF) or enter custom text, and instantly generate a **QR code** for it.

<img width="1918" height="1017" alt="1" src="https://github.com/user-attachments/assets/b3f06b58-4822-40f0-9354-fa5c734c8a5d" />

---

## 🚀 Features
- **File Upload Support**:
  - `.txt` → Reads file content and encodes it.
  - `.png` & `.pdf` → Uses file name as QR code data.
- **Manual Input Option**: Enter any text and generate a QR code.
- **High Error Correction** (`H` level) for better scan reliability.
- **Download Option**: Save generated QR code as a PNG file.
- **Responsive Layout**: QR code displayed on the left, download button on the right.

---
<img width="1918" height="1012" alt="2" src="https://github.com/user-attachments/assets/f1064cd8-5ea0-444f-b500-9c4cc0aa3bac" />

##  How It Works
1. **Upload a file** or **type your own data**.
2. The app will **generate a QR code** from the content or file name.
3. Click the **Download QR Code** button to save it locally.
