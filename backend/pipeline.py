import os
import sys
import tempfile
from PIL import Image
import io
import uuid
from gradio_client import Client, handle_file

# Fix Windows console unicode encode errors
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

init_error = None

# ✅ Initialize Gradio Client correctly
try:
    hf_token = os.getenv("HF_TOKEN")

    if not hf_token:
        raise ValueError("HF_TOKEN is missing in environment variables")

    # Set token for gradio client
    os.environ["HF_TOKEN"] = hf_token

    print("HF_TOKEN loaded successfully ✅")

    client = Client("yisol/IDM-VTON")

except Exception as e:
    init_error = str(e)
    print(f"❌ Failed to initialize IDM-VTON client: {e}")
    client = None


def process_tryon(user_image_bytes: bytes, garment_image_bytes: bytes) -> tuple[Image.Image, str]:
    """
    Virtual Try-On pipeline using IDM-VTON
    """

    if not client:
        raise RuntimeError(f"IDM-VTON API Client failed to initialize. Reason: {init_error}")

    recommended_size = "M"

    with tempfile.TemporaryDirectory() as temp_dir:
        # Save input images
        user_img_path = os.path.join(temp_dir, f"user_{uuid.uuid4().hex}.jpg")
        garment_img_path = os.path.join(temp_dir, f"garment_{uuid.uuid4().hex}.jpg")

        user_pil = Image.open(io.BytesIO(user_image_bytes)).convert("RGB")
        user_pil.save(user_img_path, format="JPEG")

        garment_pil = Image.open(io.BytesIO(garment_image_bytes)).convert("RGB")
        garment_pil.save(garment_img_path, format="JPEG")

        try:
            print("🚀 Calling IDM-VTON API...")

            result_path = client.predict(
                {"background": handle_file(user_img_path), "layers": [], "composite": None},
                handle_file(garment_img_path),
                "A high-quality clothing item",
                True,
                True,
                30,
                42,
                api_name="/tryon"
            )

            # Handle response format
            if isinstance(result_path, (list, tuple)):
                result_path = result_path[0]

            print("✅ AI processing complete")

            final_img = Image.open(result_path).convert("RGB")
            return final_img, recommended_size

        except Exception as e:
            print(f"❌ API Error: {e}")
            raise RuntimeError(f"Failed to process via IDM-VTON API: {str(e)}")