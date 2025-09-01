import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("svr_model.sav", "rb"))

st.title("💻 Laptop Price Prediction")

# --- INPUT FIELDS ---

brand = st.selectbox("Brand", ["Dell", "HP", "Lenovo", "Asus", "Apple"])  # training ke options use karna
name = st.text_input("Laptop Name")
spec_rating = st.slider("Spec Rating", 1, 10, 5)

processor = st.selectbox("Processor", ["i3", "i5", "i7", "Ryzen 5", "Ryzen 7"])
CPU = st.selectbox("CPU", ["Intel", "AMD"])

Ram = st.number_input("RAM (GB)", 2, 64, 8)
Ram_type = st.selectbox("RAM Type", ["DDR3", "DDR4", "DDR5"])

ROM = st.number_input("ROM (GB)", 128, 2048, 512, step=128)
ROM_type = st.selectbox("ROM Type", ["HDD", "SSD"])

GPU = st.selectbox("GPU", ["Intel", "NVIDIA", "AMD"])

display_size = st.number_input("Display Size (inches)", 10.0, 20.0, 15.6)
resolution_width = st.number_input("Resolution Width", 800, 4000, 1920)
resolution_height = st.number_input("Resolution Height", 600, 2500, 1080)

OS = st.selectbox("Operating System", ["Windows", "Mac", "Linux", "DOS"])
warranty = st.selectbox("Warranty", ["1 year", "2 year", "3 year"])

# --- PREDICTION ---
if st.button("Predict Price"):
    # NOTE: Categorical encoding must match training
    # Example (agar label encoder use kiya tha to load from pickle)
    # yaha for demo simple encoding
    feature_list = [brand, name, spec_rating, processor, CPU, Ram, Ram_type, ROM, ROM_type,
                    GPU, display_size, resolution_width, resolution_height, OS, warranty]
    
    # yaha encode karna padega
    # For now, dummy encode (replace with your encoder logic)
    features_encoded = np.array([len(str(f)) for f in feature_list]).reshape(1, -1)
    
    prediction = model.predict(features_encoded)[0]
    st.success(f"💰 Predicted Laptop Price: ₹{prediction:,.2f}")
