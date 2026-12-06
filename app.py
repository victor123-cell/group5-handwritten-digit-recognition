from pathlib import Path
import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps

MODEL_PATH = Path("artifacts/digit_model.keras")

st.set_page_config(page_title="Handwritten Digit Recognizer", page_icon="🔢")
st.title("Handwritten Digit Recognizer")
st.write("Upload an image containing one handwritten digit from 0 to 9.")

@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        return None
    return tf.keras.models.load_model(MODEL_PATH)

model = load_model()
if model is None:
    st.error("The trained model is missing. Run train_model.py first.")
    st.stop()

upload = st.file_uploader("Upload a digit image", type=["png", "jpg", "jpeg"])

def prepare_image(image):
    image = ImageOps.grayscale(image)
    image = ImageOps.autocontrast(image)
    if np.asarray(image).mean() > 127:
        image = ImageOps.invert(image)
    image.thumbnail((20, 20))
    canvas = Image.new("L", (28, 28), 0)
    canvas.paste(image, ((28-image.width)//2, (28-image.height)//2))
    return (np.asarray(canvas).astype("float32") / 255.0).reshape(1, 28, 28, 1)

if upload:
    image = Image.open(upload).convert("RGB")
    st.image(image, caption="Uploaded image", width=220)
    if st.button("Recognise digit"):
        scores = model.predict(prepare_image(image), verbose=0)[0]
        digit = int(np.argmax(scores))
        st.success(f"Predicted digit: {digit}")
        st.write(f"Model confidence: {scores[digit] * 100:.1f}%")
        st.bar_chart({str(i): float(scores[i]) for i in range(10)})
