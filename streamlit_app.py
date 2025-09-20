import streamlit as st
import openai
from diffusers import StableDiffusionPipeline
import torch

st.title("🖼️ Text-to-Image Generator")

# Sidebar for model selection
model_choice = st.sidebar.radio("Choose a model:", ["Stable Diffusion", "DALL·E"])

prompt = st.text_area("Enter your prompt:", "A futuristic city in the clouds")

if st.button("Generate Image"):
    if model_choice == "Stable Diffusion":
        st.write("Using Stable Diffusion...")
        pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16
        ).to("cuda" if torch.cuda.is_available() else "cpu")
        image = pipe(prompt).images[0]
        st.image(image, caption="Generated Image")
        image.save("output.png")
        with open("output.png", "rb") as file:
            st.download_button("Download Image", file, "generated.png")
    
    elif model_choice == "DALL·E":
        st.write("Using OpenAI DALL·E...")
        openai.api_key = st.secrets["OPENAI_API_KEY"]
        response = openai.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="512x512"
        )
        image_url = response.data[0].url
        st.image(image_url, caption="Generated Image")
        st.write(f"[🔗 Open Image in Browser]({image_url})")
