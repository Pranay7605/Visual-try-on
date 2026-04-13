@app.post("/process")
async def process_images(user_image: UploadFile = File(...), garment_image: UploadFile = File(...)):

    print("🚀 API HIT")

    # ✅ Read files
    user_data = await user_image.read()
    cloth_data = await garment_image.read()

    # ✅ Paths
    user_path = os.path.join(UPLOAD_FOLDER, "user.jpg")
    cloth_path = os.path.join(UPLOAD_FOLDER, "cloth.jpg")

    # ✅ Save user image
    with open(user_path, "wb") as f:
        f.write(user_data)

    print("✅ User saved at:", user_path)

    # ✅ Save cloth image
    with open(cloth_path, "wb") as f:
        f.write(cloth_data)

    print("✅ Cloth saved at:", cloth_path)

    # 🔥 CHECK IF FILES REALLY EXIST
    print("User exists:", os.path.exists(user_path))
    print("Cloth exists:", os.path.exists(cloth_path))

    # ✅ Remove background
    clean_cloth_path = os.path.join(UPLOAD_FOLDER, "clean_output.png")
    clean_cloth_path = remove_background(cloth_path, clean_cloth_path)

    print("✅ Clean cloth created:", clean_cloth_path)

    # ✅ Get pose
    points = get_body_landmarks(user_path)

    if not points:
        return {"error": "Body not detected"}

    # ✅ Overlay
    output_path = os.path.join(RESULT_FOLDER, "result.png")
    overlay_cloth(user_path, clean_cloth_path, output_path, points)

    return {
        "status": "success",
        "result_url": "/result/result.png",
        "recommended_size": "XL"
    }