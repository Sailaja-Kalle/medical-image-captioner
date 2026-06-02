

```markdown
# 🏥 Medical Image Captioner

An AI-powered web app that analyzes medical images and generates clinical descriptions using Google Gemini Vision AI. Upload any medical image and get instant clinical insights!

## 🌐 Live Demo
👉 [Click here to try the app](https://medical-image-captioner-l7xvds7hwsv72k2xdnhuvz.streamlit.app)

## ✨ Features
- 📤 Upload any medical image (X-ray, skin lesion, retinal scan, wound photo)
- 🤖 AI instantly generates a detailed clinical description
- 🔍 Detects abnormalities like scoliosis, pneumonia, lesions
- 💊 Recommends whether to consult a doctor
- 🎨 Beautiful UI with sky blue, pink, purple and gold gradient colors
- ⚠ Always includes medical disclaimer

## 🛠 Tech Stack
- **Python 3.11**
- **Streamlit** — Web UI framework
- **Google Gemini 2.5 Flash** — Multimodal Vision AI model
- **Pillow** — Image processing
- **Google Generative AI SDK**

## 🚀 How to Run Locally

1. Clone this repository
```
git clone https://github.com/Sailaja-Kalle/medical-image-captioner.git
cd medical-image-captioner
```

2. Create virtual environment
```
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```
pip install -r requirements.txt
```

4. Add your Gemini API key in `.streamlit/secrets.toml`
```
GEMINI_API_KEY = "your_api_key_here"
```

5. Run the app
```
streamlit run app.py
```

## 📸 How It Works
1. User uploads a medical image (JPG/PNG)
2. Image is sent to Google Gemini 2.5 Flash Vision AI
3. AI analyzes the image clinically
4. Detailed description with observations and recommendations is displayed

## ⚠ Disclaimer
This app is for **educational purposes only**. AI-generated descriptions are **not a substitute** for professional medical diagnosis. Always consult a qualified doctor for proper medical advice.

## 👩‍💻 Built By
**Sailaja** — Healthcare AI Project  
Built with ❤ using Python, Streamlit and Google Gemini AI
```


