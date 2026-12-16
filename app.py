import streamlit as st
from PIL import Image
import numpy as np

st.set_page_config(page_title="Fruit Ripeness Detection", page_icon="🍎")
st.title("🍎 Fruit Ripeness Detection")
st.write("Upload a fruit photo to get a simple visual ripeness estimate.")

fruit = st.selectbox("Choose fruit", ["Banana", "Mango", "Apple", "Tomato"])
uploaded = st.file_uploader("Upload fruit image", type=["jpg", "jpeg", "png"])

def estimate_ripeness(img, fruit_name):
    img = img.convert("RGB").resize((150, 150))
    a = np.asarray(img).astype(float)
    r, g, b = a[:,:,0], a[:,:,1], a[:,:,2]
    if fruit_name == "Banana":
        yellow = ((r > 150) & (g > 130) & (b < 130)).mean()
        green = ((g > r * 1.08) & (g > b * 1.15)).mean()
        brown = ((r > 70) & (r < 160) & (g < 120) & (b < 100)).mean()
        if brown > 0.12: return "Overripe"
        if yellow > 0.18: return "Ripe"
        if green > 0.12: return "Unripe"
    else:
        # A simple colour-based demonstration, not a trained ML model.
        red = ((r > g * 1.18) & (r > b * 1.15)).mean()
        green = ((g > r * 1.08) & (g > b * 1.08)).mean()
        dark = ((r < 95) & (g < 95) & (b < 95)).mean()
        if dark > 0.25: return "Overripe"
        if red > 0.18: return "Ripe"
        if green > 0.18: return "Unripe"
    return "Ripe (visual estimate)"

if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Uploaded fruit", use_container_width=True)
    if st.button("Detect Ripeness"):
        result = estimate_ripeness(image, fruit)
        st.subheader(f"Estimated result: {result}")
        st.warning("This is a basic colour-based visual demo, not a trained machine-learning model. Lighting, background and fruit variety can affect the result. It does not determine taste or food safety.")
