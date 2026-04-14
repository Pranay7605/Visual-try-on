from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import asyncio

from pipeline import process_tryon

app = FastAPI()

# ✅ Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Health check
@app.get("/")
def root():
    return {"status": "ok", "message": "AI Fashion Fit API is running."}


# ✅ MAIN PROCESS API
@app.post("/process")
async def process_images(
    user_image: UploadFile = File(...),
    garment_image: UploadFile = File(...)
):
    try:
        print("📥 Received images")

        # 🔥 Read image bytes
        user_bytes = await user_image.read()
        garment_bytes = await garment_image.read()

        print("🚀 Sending to VTON pipeline...")

        # 🔥 Run pipeline in thread (IMPORTANT)
        future = asyncio.to_thread(process_tryon, user_bytes, garment_bytes)

        result = await asyncio.wait_for(future, timeout=120.0)

        # ❌ Handle failure
        if result == "ERROR":
            raise Exception("VTON failed or quota exceeded")

        # ✅ Unpack result
        result_img, recommended_size = result

        print("✅ RESULT IMAGE:", result_img)

        # ✅ FINAL RESPONSE (FRONTEND USES THIS)
        return JSONResponse({
            "status": "success",
            "output": result_img
        })

    except asyncio.TimeoutError:
        raise HTTPException(status_code=504, detail="VTON Timeout (HuggingFace slow)")
    except Exception as e:
        print("❌ ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))