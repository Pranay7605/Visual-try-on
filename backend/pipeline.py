from gradio_client import Client, handle_file
import tempfile
import os

# 🔥 Initialize client globally to avoid repeated handshakes
# This significantly improves performance for subsequent calls
try:
    print("📡 Connecting to IDM-VTON Space...")
    client = Client("yisol/IDM-VTON")
except Exception as e:
    print(f"⚠️ Warning: Failed to initialize VTON client: {e}")
    client = None

def process_tryon(user_bytes, garment_bytes):
    if not client:
        # Try to re-initialize once if it failed at startup
        try:
            temp_client = Client("yisol/IDM-VTON")
        except Exception as e:
            raise Exception(f"VTON Client is not available: {str(e)}")
    else:
        temp_client = client

    print("🚀 Calling IDM-VTON API...")

    # 🔥 Save bytes to temp files (essential for gradio_client)
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as user_file:
        user_file.write(user_bytes)
        user_path = user_file.name

    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as garment_file:
        garment_file.write(garment_bytes)
        garment_path = garment_file.name

    try:
        # 🔥 Call model with correct parameter names for IDM-VTON API
        # The API expects a dictionary for the person image (ImageEditor)
        # and 'garm_img' for the garment image.
        result = temp_client.predict(
            dict={"background": handle_file(user_path), "layers": [], "composite": None},
            garm_img=handle_file(garment_path),
            garment_des="garment", # Placeholder description
            is_checked=True,
            is_checked_crop=False,
            denoise_steps=30,
            seed=42,
            api_name="/tryon"
        )

        print("🧠 RAW RESULT:", result)

        # 🔥 Extract output image path
        if isinstance(result, (list, tuple)) and len(result) > 0:
            output_image_path = result[0]
        else:
            output_image_path = result

        print("✅ FINAL IMAGE PATH:", output_image_path)

        # Clean up input temp files
        os.unlink(user_path)
        os.unlink(garment_path)

        # 🔥 Return the local file path and a mock size
        return output_image_path, "XL"

    except Exception as e:
        # Clean up on failure
        if os.path.exists(user_path): os.unlink(user_path)
        if os.path.exists(garment_path): os.unlink(garment_path)
        print("❌ VTON ERROR:", str(e))
        raise e # Re-raise to let main.py handle it correctly