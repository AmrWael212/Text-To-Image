# 🖼️ Text-to-Image Generator (Stable Diffusion + DALL·E)

This project generates AI images from text prompts using **Hugging Face Diffusers (Stable Diffusion)** and **OpenAI DALL·E**.
It comes with a **Streamlit UI** for easy use.

## 🚀 Features
- Enter text prompt → generate image
- Choose model: Stable Diffusion or DALL·E
- Download generated images
- Adjustable resolution, inference steps, guidance scale

## ⚙️ Setup
```bash
git clone https://github.com/YOUR_USERNAME/text-to-image-generator.git
cd text-to-image-generator
pip install -r requirements.txt
```

## ▶️ Run
```bash
streamlit run streamlit_app.py
```

## 🔑 API Keys
- **Stable Diffusion**: some models require `HF_TOKEN`
- **DALL·E**: set `OPENAI_API_KEY`
