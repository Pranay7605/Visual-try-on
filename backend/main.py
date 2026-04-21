from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import asyncio
import os
import shutil
import uuid
import socket

from pipeline import process_tryon

app = FastAPI()

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)
app.mount("/outputs", StaticFiles(directory=OUTPUT_DIR), name="outputs")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "message": "AI Fashion Fit API is running."}

@app.get("/recommendations")
def get_recommendations(gender: str = "unisex", occasion: str = "casual", weather: str = "warm"):
    return [
        {"id": 1, "name": "Classic Linen Shirt", "category": "Upper-body", "price": 45.00},
        {"id": 2, "name": "Relaxed Chinos", "category": "Lower-body", "price": 55.00},
    ]

@app.post("/process")
async def process_images(
    user_image: UploadFile = File(...),
    garment_image: UploadFile = File(...)
):
    try:
        print("🚀 API HIT")
        user_bytes = await user_image.read()
        garment_bytes = await garment_image.read()

        future = asyncio.to_thread(process_tryon, user_bytes, garment_bytes)
        result_path = await asyncio.wait_for(future, timeout=370.0)

        if not result_path:
            raise Exception("No result path returned.")

        filename = f"out_{uuid.uuid4().hex[:8]}.png"
        final_path = os.path.join(OUTPUT_DIR, filename)

        if isinstance(result_path, str) and result_path.startswith("http"):
            import httpx
            async with httpx.AsyncClient() as client:
                resp = await client.get(result_path, timeout=60.0)
                if resp.status_code == 200:
                    with open(final_path, "wb") as f:
                        f.write(resp.content)
                else:
                    raise Exception(f"Failed to download result from {result_path}")
        else:
            if not os.path.exists(result_path):
                raise Exception(f"Local result not found: {result_path}")
            shutil.copy(result_path, final_path)

        print(f"✅ RESULT SAVED: {final_path}")
        return {
            "status": "success",
            "result_url": f"/outputs/{filename}",
            "recommended_size": "XL"
        }

    except asyncio.TimeoutError:
        raise HTTPException(status_code=504, detail="Processing timed out.")
    except Exception as e:
        print("❌ ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))


def find_free_port(start=8001, end=8010):
    """Find a free port automatically."""
    for port in range(start, end):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('localhost', port)) != 0:
                return port
    return start  # fallback


if __name__ == "__main__":
    import uvicorn
    port = find_free_port()
    if port != 8001:
        print(f"⚠️  Port 8001 is busy. Starting on port {port} instead.")
        print(f"⚠️  Update App.jsx fetch URL to http://127.0.0.1:{port}/process")
    else:
        print(f"✅ Starting on port {port}")
    uvicorn.run(app, host="0.0.0.0", port=port)