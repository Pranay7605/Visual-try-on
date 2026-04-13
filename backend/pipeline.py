import os
import sys
import tempfile
from PIL import Image
import io
import uuid
from gradio_client import Client, handle_file

# Fix Windows console unicode encode errors (since Gradio client tries to print a utf-8 checkmark)
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

init_error = None
# Initialize Gradio Client for the state-of-the-art IDM-VTON Space
try:
    # Use token from Render environment
    os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN")

    client = Client("yisol/IDM-VTON")

except Exception as e:
    init_error = str(e)
    print(f"Warning: Could not connect to IDM-VTON space immediately. {e}")
    client = None

def process_tryon(user_image_bytes: bytes, garment_image_bytes: bytes) -> tuple[Image.Image, str]:
    """
    Main virtual try-on processing pipeline using IDM-VTON.
    1. Saves images to temporary paths.
    2. Sends them to the IDM-VTON Gradio API.
    3. Retrieves and returns the stunning photorealistic result.
    4. Provides a fallback size recommendation.
    """
    if not client:
        raise RuntimeError(f"IDM-VTON API Client failed to initialize. Reason: {init_error}")
        
    # Standard size prediction fallback since we aren't running local landmark detection anymore
    recommended_size = "M" 
    
    with tempfile.TemporaryDirectory() as temp_dir:
        # 1. Save bytes to temporary image files
        user_img_path = os.path.join(temp_dir, f"user_{uuid.uuid4().hex}.jpg")
        garment_img_path = os.path.join(temp_dir, f"garment_{uuid.uuid4().hex}.jpg")
        
        user_pil = Image.open(io.BytesIO(user_image_bytes)).convert("RGB")
        user_pil.save(user_img_path, format="JPEG")
        
        garment_pil = Image.open(io.BytesIO(garment_image_bytes)).convert("RGB")
        garment_pil.save(garment_img_path, format="JPEG")
        
        # 2. Call the IDM-VTON Gradio API
        # The IDM-VTON predict signature (standard as of latest iteration):
        # - person image (dict with "background")
        # - garment image (handle_file)
        # - garment description (str)
        # - apply_garment_mask (bool)
        # - is_checked (bool)
        # - steps (int)
        # - seed (int)
        try:
            result_path = client.predict(
                {"background": handle_file(user_img_path), "layers": [], "composite": None},
                handle_file(garment_img_path),
                "A high-quality clothing item", # garment description
                True, # use auto crop/masking
                True, # is checked
                30,   # num inference steps
                42,   # random seed
                api_name="/tryon"
            )
            
            # The result from Gradio is usually a tuple where the first item is the image URL/path
            if isinstance(result_path, (list, tuple)):
                result_path = result_path[0]
                
            # Read the output image
            final_img = Image.open(result_path).convert("RGB")
            return final_img, recommended_size
            
        except Exception as e:
            # Check if this could be API signature mismatch and provide informative error
            raise RuntimeError(f"Failed to process via external Try-On API: {str(e)}\n\nIf the public space structure changed, consider using 'Kwai-Kolors/Kolors-Virtual-Try-On' as a fallback.")
