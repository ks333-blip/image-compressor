# 🖼️ Image Compressor – Python Automation Project

A beginner-friendly Python tool that automatically resizes and compresses images with just one command.  
Supports JPG, JPEG, PNG, and WebP formats.

Perfect project for learning:
- File automation
- Working with image processing (Pillow)
- Python scripting
- Command-line tools
- Real data engineering workflows (ETL style)

---

## 🚀 Features

✔ Batch compress entire folder  
✔ Maintains aspect-ratio  
✔ Reduces file size significantly  
✔ Supports JPG, JPEG, PNG, WebP  
✔ Beginner-friendly and easy to extend  
✔ Useful real-world automation tool

---

## 📁 Project Structure

image-compressor/
│── main.py
│── src/
│ ├── init.py
│ └── compressor.py
│── input_images/ # your images
│── output_images/ # compressed images
│── README.md


---

## ⚙️ Installation

Install Pillow:


---

## 🕹️ Usage

Run the script:
python main.py input_images output_images

You will see:
Processed → myphoto.png
Processed → image1.jpg
✔ All images resized and compressed successfully!

---

## 🧠 How It Works

1. Reads all image files from the input folder  
2. Resizes them while keeping aspect ratio  
3. Applies compression to reduce file size  
4. Saves optimized images into the output folder  

---

## 🔧 Customization

You can adjust:

### Image width:
```python
resize_and_compress(..., width=600)

Compression quality:
resize_and_compress(..., quality=50)


