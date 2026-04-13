# AI Fashion Fit & Virtual Try-On System

This document outlines the system architecture and implementation plan for building the AI Fashion Fit & Virtual Try-On System.

## User Review Required

> [!IMPORTANT]
> True state-of-the-art virtual try-on models (like CP-VTON or VITON-HD) require massive datasets, deep learning frameworks (PyTorch), and heavy pre-trained weights to run effectively, which often take minutes per image on a CPU. 
> To ensure this web application can be built, verified, and run smoothly on your local machine, the plan uses an **OpenCV + MediaPipe** based custom processing pipeline. We will use `rembg` for garment segmentation, compute pose landmarks, and use affine transformations (warping and scaling) to align the garment over the user. The architecture will be strictly modular so you can seamlessly swap out this basic engine for a deep-learning API or heavier local PyTorch models in the future. Please confirm if this approach is suitable for your goals!

## Proposed Architecture

### 1. Backend (Python + FastAPI)
*   **FastAPI Framework**: To create high-performance REST APIs.
*   **API Routes**: 
    *   `POST /upload`: Handles the uploading of user and garment images.
    *   `POST /process`: Triggers the AI pipeline and returns the URL of the processed image.
*   **AI Pipeline (`pipeline.py`)**:
    *   **Garment Segmentation**: Use `rembg` (U-2-Net based) to remove the background of the uploaded garment.
    *   **Pose Estimation**: Use Google's `mediapipe` to detect key body landmarks (shoulders, waist, etc.).
    *   **Size Recommendation**: Calculate the heuristic aspect ratio of the user's torso and shoulders to output a mock size (S, M, L, XL).
    *   **Garment Warping & Overlay**: Extract bounding boxes of the user's torso, resize the segmented garment based on shoulder width, apply an OpenCV-based warp to fit the perspective, and overlay it accurately on the body.

### 2. Frontend (React + Vite + Tailwind CSS)
*   **Framework**: Vite + React for lightning-fast build and iteration.
*   **Styling**: Tailwind CSS with a clean, sleek, e-commerce aesthetic. We will add bespoke styling and modern typography (e.g., Inter).
*   **Components**:
    *   **Image Uploaders**: Drag-and-drop zones for User Photo and Garment Photo.
    *   **Processing Screen**: A modern loader with status messages communicating the AI processing stages.
    *   **Results View**: A React Compare Slider component allowing the user to seamlessly compare the "Before" (original image) and "After" (virtual try-on result). A download button and "Recommended Size" display will be included.

### Directory Structure

```text
/ (project root)
├── backend/
│   ├── main.py (FastAPI endpoints)
│   ├── pipeline.py (Computer Vision logic)
│   ├── requirements.txt
│   ├── uploads/ (temp storage for raw files)
│   ├── outputs/ (processed results)
│   └── utils/
└── frontend/
    ├── package.json
    ├── tailwind.config.js
    ├── index.html
    └── src/
        ├── App.jsx
        ├── components/
        │   ├── ImageUpload.jsx
        │   ├── TryOnResult.jsx
        │   └── Loader.jsx
        └── index.css
```

## Step-by-Step Implementation

### Phase 1: Backend Setup & AI Pipeline
1. Setup Python virtual environment and install dependencies (`fastapi`, `uvicorn`, `mediapipe`, `opencv-python`, `rembg`, `pillow`, `python-multipart`).
2. Write the AI processing pipeline (`pipeline.py`) using OpenCV for scaling and `mediapipe` for landmark extraction.
3. Build the FastAPI server (`main.py`) to handle file uploads, trigger the pipeline, and serve the result image.

### Phase 2: Frontend Setup & UI Foundation
1. Initialize a React Vite project.
2. Install `tailwindcss`, `lucide-react` (for icons), and `react-compare-slider`.
3. Create the base layout and design system (colors, typography).

### Phase 3: Integration & Polish
1. Build the Drag and Drop Image Uploaders.
2. Link the frontend upload actions to the backend API via Axios/Fetch fetch.
3. Handle the loading state and display the final result component.

## Open Questions

1. Do you have any specific color themes in mind for the UI, or would you prefer me to design a modern dark-mode or sleek light-mode e-commerce look?
2. Are you testing on any specific images, or should I generate some test images for the pipeline validation?

## Verification Plan

### Automated/Manual Tests
*   Start the FastAPI development server and verify the health check endpoint.
*   Run the React development server.
*   We will provide standard test images (a full-body model and an isolated t-shirt).
*   Perform an end-to-end integration test through the UI to verify that the final composite image is correctly generated.
