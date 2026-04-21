import os
import tempfile
from dotenv import load_dotenv
from gradio_client import Client, handle_file


def get_colab_url():
    """Re-reads .env on every request — no backend restart needed after URL update."""
    load_dotenv(override=True)
    return (os.getenv("SPACE_ID") or "").strip()


def call_api(client_url, user_path, garment_path, endpoint="/tryon"):
    """Call any IDM-VTON compatible endpoint."""
    kwargs = {"httpx_kwargs": {"timeout": 360.0}}
    client = Client(client_url, **kwargs)
    result = client.predict(
        dict={"background": handle_file(user_path), "layers": [], "composite": None},
        garm_img=handle_file(garment_path),
        garment_des="Upper-body",
        is_checked=True,
        is_checked_crop=False,
        denoise_steps=30,
        seed=-1,
        api_name=endpoint
    )
    if isinstance(result, (list, tuple)) and len(result) > 0:
        out = result[0]
    else:
        out = result
    if isinstance(out, dict):
        out = out.get("path") or out.get("url") or list(out.values())[0]
    return out


def process_tryon(user_bytes, garment_bytes):
    print("🚀 Starting Virtual Try-On...")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as f1:
        f1.write(user_bytes)
        user_path = f1.name
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as f2:
        f2.write(garment_bytes)
        garment_path = f2.name

    try:
        colab_url = get_colab_url()

        # 1. Try Colab local inference (no quota, runs IDM-VTON locally on Colab GPU)
        if colab_url:
            print(f"📡 Trying Colab: {colab_url}")
            try:
                output = call_api(colab_url, user_path, garment_path, "/tryon")
                print(f"✅ Colab success: {output}")
                return output
            except Exception as e:
                print(f"⚠️ Colab failed: {e}")

        # 2. Direct HuggingFace fallback
        print("📡 Trying HuggingFace directly...")
        hf_token = os.getenv("HF_TOKEN", "")
        hf_kwargs = {"httpx_kwargs": {"timeout": 300.0}}
        if hf_token:
            hf_kwargs["token"] = hf_token
        client = Client("yisol/IDM-VTON", **hf_kwargs)
        result = client.predict(
            dict={"background": handle_file(user_path), "layers": [], "composite": None},
            garm_img=handle_file(garment_path),
            garment_des="Upper-body",
            is_checked=True,
            is_checked_crop=False,
            denoise_steps=30,
            seed=-1,
            api_name="/tryon"
        )
        if isinstance(result, (list, tuple)) and len(result) > 0:
            out = result[0]
        else:
            out = result
        if isinstance(out, dict):
            out = out.get("path") or out.get("url") or list(out.values())[0]
        print(f"✅ HuggingFace success: {out}")
        return out

    except Exception as e:
        error_msg = str(e)
        if "IndexError" in error_msg:
            msg = "AI Error: Could not detect a full body in the photo. Please upload a full standing photo (head to waist/feet) where your chest and arms are clearly visible."
            print(f"❌ VTON failed (Bad Input Photo): {msg}")
            raise Exception(msg)
            
        print(f"❌ All sources failed: {error_msg}")
        raise Exception(error_msg)

    finally:
        for p in [user_path, garment_path]:
            if os.path.exists(p):
                os.unlink(p)