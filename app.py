import streamlit as st
import random

# App Title
st.title("🐄 Cattle & Buffalo Breed Recognition")
st.write("Upload an image of cattle or buffalo, and the app will predict the breed.")

# Dummy list of breeds (for demo purpose)
breeds = ["Gir Cow", "Sahiwal Cow", "Red Sindhi", "Murrah Buffalo", "Mehsana Buffalo"]

# File uploader
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display uploaded image
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

    # For demo: randomly choose a breed
    predicted_breed = random.choice(breeds)

    st.success(f"✅ Predicted Breed: *{predicted_breed}*")
    st.write("(Note: This is a prototype. A real AI model will replace the dummy prediction.)")

# Footer
st.markdown("---")
st.caption("Prototype developed for Hackathon - Cattle & Buffalo Breed Recognition")