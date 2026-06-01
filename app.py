import streamlit as st
import google.generativeai as genai
from PIL import Image

# API Configuration
genai.configure(api_key="AIzaSyDsb_eOTIafCCpcs2kl-4fWGabPidfeZww")
model = genai.GenerativeModel("gemini-2.5-flash")

# Page config
st.set_page_config(
    page_title="Medical Image Captioner",
    page_icon="🏥",
    layout="centered"
)

# Custom CSS styling
st.markdown("""
    <style>
    /* Background */
    .stApp {
        background: linear-gradient(135deg, #e0f7ff, #f9e6ff, #fff9e6);
    }

    /* Title */
    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 800;
        background: linear-gradient(90deg, #0099cc, #cc66ff, #ffcc00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 10px 0;
    }

    /* Subtitle */
    .subtitle {
        text-align: center;
        font-size: 16px;
        color: #7a5fa0;
        margin-bottom: 30px;
    }

    /* Upload box */
    .stFileUploader {
        background: linear-gradient(135deg, #cceeff, #f0d9ff);
        border-radius: 16px;
        padding: 10px;
        border: 2px dashed #cc66ff;
    }

    /* Analyze button */
    .stButton > button {
        background: linear-gradient(90deg, #0099cc, #cc66ff, #ffcc00);
        color: white;
        font-size: 18px;
        font-weight: 700;
        border: none;
        border-radius: 30px;
        padding: 12px 40px;
        width: 100%;
        cursor: pointer;
        transition: transform 0.2s;
    }
    .stButton > button:hover {
        transform: scale(1.03);
        color: white;
    }

    /* Result box */
    .result-box {
        background: linear-gradient(135deg, #e6f9ff, #f9e6ff, #fffbe6);
        border-left: 6px solid #cc66ff;
        border-radius: 16px;
        padding: 20px 25px;
        margin-top: 20px;
        font-size: 15px;
        color: #2d2d2d;
        box-shadow: 0 4px 15px rgba(204,102,255,0.15);
    }

    /* Warning box */
    .stAlert {
        border-radius: 12px;
        font-weight: 600;
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: #cc66ff !important;
    }

    /* Image caption */
    .stImage > div > div > p {
        color: #7a5fa0;
        font-weight: 600;
    }

    /* Footer */
    .footer {
        text-align: center;
        margin-top: 40px;
        font-size: 13px;
        color: #aa88cc;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-title">🏥 Medical Image Captioner</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">✨ Upload a medical image and let AI describe it clinically in seconds</div>', unsafe_allow_html=True)

# Divider
st.markdown("---")

# Upload section
st.markdown("### 📤 Upload Your Medical Image")
uploaded_file = st.file_uploader("Supported formats: JPG, JPEG, PNG", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        st.image(image, caption="🖼 Uploaded Image", use_container_width=True)

    st.markdown("---")

    if st.button("🔬 Analyze Image"):
        with st.spinner("🤖 AI is analyzing your image... please wait"):
            prompt = """You are a medical assistant. Look at this medical image carefully 
            and provide a clinical description. Mention what you observe, any abnormalities 
            you notice, and suggest whether the person should consult a doctor. 
            Always end with a disclaimer that this is not a final diagnosis."""

            response = model.generate_content([prompt, image])

        st.markdown("### 📋 AI Clinical Description")
        st.markdown(f'<div class="result-box">{response.text}</div>', unsafe_allow_html=True)

        st.warning("⚠ This is an AI-generated description only. Always consult a qualified doctor for proper diagnosis.")

# Footer
st.markdown('<div class="footer">Built with ❤ using Streamlit & Google Gemini AI</div>', unsafe_allow_html=True)