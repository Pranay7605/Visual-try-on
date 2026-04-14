from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import os
import io
import uuid
import asyncio
import shutil
from PIL import Image
from pipeline import process_tryon

app = FastAPI(title="AI Fashion Fit API")

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup directories
UPLOAD_DIR = "uploads"
OUTPUT_DIR = "outputs"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

@app.get("/")
def health_check():
    return {"status": "ok", "message": "AI Fashion Fit API is running."}

# Mock dataset for outfit recommendations
OUTFIT_DB = [
    {"id": 1, "name": "Classic White Tee", "type": "Tops", "gender": "unisex", "occasion": "casual", "weather": "warm", "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=400&q=80"},
    {"id": 2, "name": "Navy Business Suit", "type": "Outerwear", "gender": "male", "occasion": "formal", "weather": "cool", "image": "https://images.unsplash.com/photo-1594938298598-7c912ae1ef1b?auto=format&fit=crop&w=400&q=80"},
    {"id": 3, "name": "Summer Floral Dress", "type": "Full Body", "gender": "female", "occasion": "party", "weather": "hot", "image": "https://images.unsplash.com/photo-1572804013309-8c98e09f1cb4?auto=format&fit=crop&w=400&q=80"},
    {"id": 4, "name": "Cozy Wool Sweater", "type": "Tops", "gender": "unisex", "occasion": "casual", "weather": "cold", "image": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?auto=format&fit=crop&w=400&q=80"},
    {"id": 5, "name": "Athletic Wear Set", "type": "Full Body", "gender": "unisex", "occasion": "gym", "weather": "warm", "image": "https://images.unsplash.com/photo-1518310383802-640c2de311b2?auto=format&fit=crop&w=400&q=80"}
]

@app.get("/recommendations")
def get_recommendations(gender: str = "unisex", occasion: str = "casual", weather: str = "warm"):
    """
    Returns outfit recommendations based on basic criteria.
    """
    results = []
    for item in OUTFIT_DB:
        if (item["gender"] == gender or item["gender"] == "unisex") and \
           (item["occasion"] == occasion) and \
           (item["weather"] == weather or item["weather"] == "warm"):
            results.append(item)
            
    # Fallback if too restrictive
    if not results:
        results = [OUTFIT_DB[0], OUTFIT_DB[3]]
        
    return JSONResponse({"recommendations": results})

@app.post("/process")
async def process_images(
    user_image: UploadFile = File(...),
    garment_image: UploadFile = File(...)
):
    """
    Endpoint to receive user and garment images, process them,
    and return the path to the result image and recommended size.
    """
    try:
        user_bytes = await user_image.read()
        garment_bytes = await garment_image.read()
        
        # Process the images in a separate thread so it doesn't block the FastAPI event loop
        # We wrap it in a strict 120-second timeout since SOTA diffusion models take 40-60s per generation.
        try:
            future = asyncio.to_thread(process_tryon, user_bytes, garment_bytes)
            result_img, recommended_size = await asyncio.wait_for(future, timeout=120.0)
        except asyncio.TimeoutError:
            raise HTTPException(status_code=504, detail="The operation timed out after 2 minutes. The HuggingFace GenAI space is taking extremely long to process.")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
            
        # Save output
        output_filename = f"result_{uuid.uuid4().hex}.png"
        output_path = os.path.join(OUTPUT_DIR, output_filename)
        
        # 🔥 HANDLE PATH vs IMAGE OBJECT
        if isinstance(result_img, str) and os.path.exists(result_img):
            # If it's a file path (typical for gradio_client), move it
            shutil.move(result_img, output_path)
        elif hasattr(result_img, "save"):
            # If it's a PIL Image, save it
            result_img.save(output_path, "PNG")
        else:
            raise HTTPException(status_code=500, detail=f"Unexpected result type from VTON pipeline: {type(result_img)}")
        
        return JSONResponse({
            "status": "success",
            "result_url": f"/result/{output_filename}",
            "recommended_size": recommended_size
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/result/{filename}")
def get_result(filename: str):
    """Serve the processed image."""
    file_path = os.path.join(OUTPUT_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Result not found.")
    return FileResponse(file_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
