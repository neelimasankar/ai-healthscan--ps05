
import streamlit as st

st.set_page_config(
    page_title="AI HealthScan",
    page_icon="👁️",
    layout="centered"
)

st.title("👁️ AI HealthScan")

st.subheader(
    "AI-Assisted Retinal Disease Screening Tool"
)

st.write("Welcome to AI HealthScan!")

st.info(
    "Our project aims to support early screening "
    "of diabetic retinopathy using retinal images."
)

home, screening, about = st.tabs(
    ["Home", "Image Screening", "About"]
)

with home:
    st.header("Welcome")
    st.write(
        "Upload a retinal image to explore "
        "our screening prototype."
    )

with screening:
    st.header("Upload Retinal Image")

    uploaded_file = st.file_uploader(
        "Choose a retinal image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        st.image(
            uploaded_file,
            caption="Uploaded Retinal Image",
            use_container_width=True
        )

        st.warning(
            "AI model is not connected yet. "
            "This is only an upload preview."
        )

with about:
    st.header("About Our Project")
    st.write("Problem ID: PS-05")
    st.write(
        "Technology: Python, Streamlit, TensorFlow"
    )

st.divider()

st.caption(
    "This prototype is not a medical diagnosis. "
    "Consult a qualified eye doctor."
)
