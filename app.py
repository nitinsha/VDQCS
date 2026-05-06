import streamlit as st
import requests
from PIL import Image

st.title("AI Visual Inspection System")

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    if st.button("Inspect"):
        # n8n running locally
        # url = "http://localhost:5678/webhook/scratch-defect"

        # using ngrok: URL changes every restart, update url with latest
        url = "https://jaybird-overuse-pushing.ngrok-free.dev/webhook/scratch-defect"
               
        # Prepare the file in the format (filename, content, content-type)
        files = {
            "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)
        }

        # Use the 'files' variable we just created
        response = requests.post(url, files=files)

        if response.status_code == 200:
            try:
                data = response.json()
                st.subheader(f"Decision: {data['decision']}")
                st.write(f"Reason: {data['reason']}")
                st.json(data["predictions"])
            except requests.exceptions.JSONDecodeError:
                st.error("Received an invalid response from n8n.")
                st.text(response.text)
        else:
            st.error(f"Error calling API: {response.status_code}")
            st.text(response.text)