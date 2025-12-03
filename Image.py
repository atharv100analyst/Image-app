import streamlit as st
from PIL import Image, ImageOps, ImageDraw
import io

st.set_page_config(page_title="Image Editor", page_icon="🖼️", layout="wide")

st.title("🖼️ Advanced Image Editor App")
st.write("Upload an image and apply transformations like rotation, mirror, grayscale, and grid lines.")

# Upload image
uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

# Function to add grid lines
def add_grid(image, lines=6):
    draw = ImageDraw.Draw(image)
    width, height = image.size

    # Vertical lines
    step_x = width // (lines + 1)
    for x in range(step_x, width, step_x):
        draw.line([(x, 0), (x, height)], fill="red", width=2)

    # Horizontal lines
    step_y = height // (lines + 1)
    for y in range(step_y, height, step_y):
        draw.line([(0, y), (width, y)], fill="red", width=2)

    return image

if uploaded_file:
    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    col1.subheader("📌 Original Image")
    col1.image(image, use_column_width=True)

    st.markdown("---")
    st.subheader("🔧 Select Operation")

    action = st.radio(
        "Choose:",
        [
            "None", "Rotate 90°", "Rotate 180°", "Rotate 270°",
            "Mirror Horizontal", "Mirror Vertical",
            "Black & White", "Add 6 Grid Lines"
        ],
        horizontal=True
    )

    processed_img = image.copy()

    if action == "Rotate 90°":
        processed_img = processed_img.rotate(-90, expand=True)

    elif action == "Rotate 180°":
        processed_img = processed_img.rotate(180, expand=True)

    elif action == "Rotate 270°":
        processed_img = processed_img.rotate(-270, expand=True)

    elif action == "Mirror Horizontal":
        processed_img = ImageOps.mirror(processed_img)

    elif action == "Mirror Vertical":
        processed_img = ImageOps.flip(processed_img)

    elif action == "Black & White":
        processed_img = ImageOps.grayscale(processed_img)

    elif action == "Add 6 Grid Lines":
        processed_img = add_grid(processed_img)

    col2.subheader("✔️ Processed Image")
    col2.image(processed_img, use_column_width=True)

    # Download button
    img_bytes = io.BytesIO()
    processed_img.save(img_bytes, format="PNG")

    st.download_button(
        "⬇️ Download Processed Image",
        data=img_bytes.getvalue(),
        file_name="edited_image.png",
        mime="image/png"
    )
else:
    st.info("⬆️ Upload an image to begin.")
