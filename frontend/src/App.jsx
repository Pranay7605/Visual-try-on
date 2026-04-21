import React, { useState } from 'react';
import ImageUpload from './components/ImageUpload';
import Loader from './components/Loader';
import TryOnResult from './components/TryOnResult';
import Recommendations from './components/Recommendations';
import { Sparkles, ArrowRight } from 'lucide-react';

function App() {
  const [userImage, setUserImage] = useState(null);
  const [garmentImage, setGarmentImage] = useState(null);
  
  const [userPreview, setUserPreview] = useState(null);
  const [garmentPreview, setGarmentPreview] = useState(null);
  
  const [isProcessing, setIsProcessing] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleUserFile = (file) => {
    setUserImage(file);
    setUserPreview(URL.createObjectURL(file));
  };

  const handleGarmentFile = (file) => {
    setGarmentImage(file);
    setGarmentPreview(URL.createObjectURL(file));
  };

  const processTryOn = async () => {
  if (!userImage || !garmentImage) return;

  setIsProcessing(true);
  setError(null);

  const formData = new FormData();
  formData.append('user_image', userImage);
  formData.append('garment_image', garmentImage);

  try {
    const response = await fetch('/api/process', {
      method: 'POST',
      body: formData,
    });

    if (!response.ok) {
      const data = await response.json().catch(() => ({ detail: "Server error occurred" }));
      throw new Error(data.detail || "Failed to process images");
    }

    const data = await response.json();
    console.log("API RESPONSE:", data);

    const backendUrl = "/api";
    setResult({
      imageUrl: `${backendUrl}${data.result_url}?t=${Date.now()}`,
      size: data.recommended_size || "XL"
    });

  } catch (err) {
    console.error("VTON Error:", err);
    if (err.message && err.message.toLowerCase().includes('fetch')) {
      setError('Cannot connect to API. If running locally, please restart your frontend (npm run dev) so proxy changes apply, and ensure backend is running.');
    } else {
      setError(err.message || 'An error occurred during processing.');
    }
  } finally {
    setIsProcessing(false);
  }
};

  const resetAll = () => {
    setUserImage(null);
    setGarmentImage(null);
    setUserPreview(null);
    setGarmentPreview(null);
    setResult(null);
    setError(null);
  };

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col font-sans">
      {/* Header */}
      <header className="bg-white border-b border-gray-100 py-6 px-8 sticky top-0 z-10 shadow-sm">
        <div className="max-w-6xl mx-auto flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="bg-gradient-to-br from-brand-500 to-indigo-600 p-2 rounded-xl">
              <Sparkles className="w-6 h-6 text-white" />
            </div>
            <h1 className="text-2xl font-bold tracking-tight text-gray-900">
              Fit<span className="text-brand-600">AI</span> Studio
            </h1>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 w-full max-w-6xl mx-auto p-8 py-12 flex flex-col items-center">
        
        {/* State 1: Error */}
        {error && (
          <div className="w-full max-w-4xl bg-red-50 border-l-4 border-red-500 p-4 mb-8 rounded-r-xl rounded-l-sm shadow-sm flex items-center justify-between">
            <div>
              <h3 className="text-red-800 font-semibold mb-1">Processing Failed</h3>
              <p className="text-red-600 text-sm">{error}</p>
            </div>
            <button onClick={() => setError(null)} className="text-red-500 hover:text-red-700 p-2">✕</button>
          </div>
        )}

        {/* State 2: Result */}
        {result ? (
          <TryOnResult 
            originalImage={userPreview} 
            resultImage={result.imageUrl} 
            recommendedSize={result.size}
            onReset={resetAll}
          />
        ) : isProcessing ? (
          /* State 3: Processing */
          <div className="w-full flex-1 flex items-center justify-center min-h-[60vh]">
            <Loader />
          </div>
        ) : (
          /* State 4: Setup (Uploads) */
          <div className="w-full max-w-4xl flex flex-col items-center">
            
            <div className="text-center mb-10">
              <h2 className="text-4xl font-bold text-gray-900 mb-4 tracking-tight">Virtual Fitting Room</h2>
              <p className="text-lg text-gray-500 max-w-2xl">Upload a full-body photo and a clothing item. Our AI will automatically dress you in the garment and recommend a perfect size.</p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-8 w-full bg-white p-8 rounded-3xl shadow-xl border border-gray-100">
              <ImageUpload
                label="Step 1: Your Photo"
                onFileSelect={handleUserFile}
                preview={userPreview}
                onClear={() => { setUserImage(null); setUserPreview(null); }}
              />
              <ImageUpload
                label="Step 2: Garment Image"
                onFileSelect={handleGarmentFile}
                preview={garmentPreview}
                onClear={() => { setGarmentImage(null); setGarmentPreview(null); }}
              />
            </div>

            <button
              onClick={processTryOn}
              disabled={!userImage || !garmentImage}
              className={`mt-10 flex items-center gap-3 px-8 py-4 rounded-full font-semibold text-lg transition-all shadow-lg ${
                userImage && garmentImage 
                  ? 'bg-gray-900 text-white hover:bg-black hover:shadow-xl hover:-translate-y-1' 
                  : 'bg-gray-200 text-gray-400 cursor-not-allowed'
              }`}
            >
              <Sparkles className="w-5 h-5" />
              Generate Try-On
              <ArrowRight className="w-5 h-5" />
            </button>
            
            <Recommendations />
            
          </div>
        )}

      </main>
    </div>
  )
}

export default App
