<<<<<<< HEAD
# AI Fashion Fit & Virtual Try-On System

This is a full-stack web application that allows users to upload a full-body photo and a clothing item, and the AI will automatically generate a realistic output where the garment is perfectly fitted and overlaid on the user's body.

## Architecture

- **Frontend**: Built with React, Vite, and Tailwind CSS. Provides a sleek e-commerce style drag-and-drop interface, loading states, and a before-and-after slider for the Try-On result.
- **Backend**: Built with Python FastAPI. Provides ultra-fast APIs to handle file uploads and image processing.
- **AI Engine**: Uses a modular computer vision pipeline:
  - **Pose Estimation**: Google MediaPipe to locate shoulders and hips.
  - **Garment Segmentation**: U-2-Net (via `rembg`) to remove the background of the uploaded garment.
  - **Warping & Alignment**: OpenCV algorithms size the garment accurately based on the user's shoulder width and overlays it onto the torso region.
  - **Size Prediction**: Mock algorithm based on the aspect ratio of the user's inferred measurements.

## Setup Instructions

### Prerequisites
You need **Node.js (18+)** and **Python (3.9+)** installed on your system.

### 1. Backend Setup

1. Open a terminal and navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Create and activate a Python virtual environment:
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the FastAPI server:
   ```bash
   python main.py
   ```
   *The server will start on http://locahost:8000*

### 2. Frontend Setup

1. Open a new terminal and navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   *The application will be available at http://localhost:5173*
   *Note: Ensure the backend is running so the `/api` proxy works!*

## Usage Guide
1. Obtain a full-body photo (facing forward, hands slightly away from the torso).
2. Obtain a clean image of a t-shirt or garment lying flat (preferably solid color or clear pattern).
3. Open the web app, and drag & drop the **Person** photo in Step 1.
4. Drag & drop the **Garment** photo in Step 2.
5. Click **Generate Try-On**.
6. The AI will process it and provide a "Before and After" slider and predict your recommended size.
=======
# Visual-try-on
>>>>>>> 76a688eace9266e9e124a1fa0fc08c9855a53725
