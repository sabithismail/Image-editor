# 🖼️ Batch Image Editor

A command-line batch image processor — resize, convert, compress, watermark, and more on hundreds of images at once!

---

## ✨ Features

| Feature | Detail |
|---|---|
| **Resize** | Resize all images to any dimension |
| **Convert** | Convert between PNG, JPG, WEBP, BMP etc. |
| **Compress** | Reduce JPEG file size with quality control |
| **Grayscale** | Convert images to black and white |
| **Rotate** | Rotate by any degree (90, 180, 270) |
| **Watermark** | Add custom text watermark to all images |
| **Thumbnail** | Generate 128x128 thumbnails |
| **Single file** | Process just one image |
| **Preview info** | See dimensions and file sizes before editing |

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

```bash
python image_editor.py
```

---

## 🖥️ Usage

```
imgbatch> folder C:\Users\sabith\Pictures
imgbatch> info
imgbatch> resize 800 600
imgbatch> convert png
imgbatch> compress 75
imgbatch> grayscale
imgbatch> rotate 90
imgbatch> watermark Sabith
imgbatch> thumbnail
imgbatch> single photo.jpg
imgbatch> quit
```

---

## 📁 Project Structure

```
image-batch-editor/
├── image_editor.py
├── requirements.txt
├── edited_images/       ← all processed images go here
└── README.md
```

---

## 🌱 Ideas to Extend

- [ ] Add brightness/contrast adjustment
- [ ] Face detection with OpenCV
- [ ] Remove background with rembg
- [ ] GUI drag-and-drop interface

---

## 📄 License

MIT — free to use, modify, and share.
