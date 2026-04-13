import React from 'react';
import { ReactCompareSlider, ReactCompareSliderImage } from 'react-compare-slider';
import { Download, RefreshCw, Shirt } from 'lucide-react';

const TryOnResult = ({ originalImage, resultImage, recommendedSize, onReset }) => {
  const handleDownload = () => {
    // Basic download trigger
    const link = document.createElement('a');
    link.href = resultImage;
    link.download = 'try-on-result.png';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  return (
    <div className="w-full max-w-4xl mx-auto flex flex-col items-center bg-white rounded-3xl p-8 shadow-xl border border-gray-100">
      <div className="text-center mb-8">
        <h2 className="text-3xl font-bold text-gray-900 mb-2">Your Virtual Try-On is Ready</h2>
        <p className="text-gray-500">Drag the slider to compare the before and after</p>
      </div>

      <div className="w-full relative rounded-2xl overflow-hidden shadow-2xl bg-gray-50 aspect-[3/4] max-h-[600px]">
        <ReactCompareSlider
          itemOne={<ReactCompareSliderImage src={originalImage} alt="Original" />}
          itemTwo={<ReactCompareSliderImage src={resultImage} alt="Try-On Result" />}
          className="w-full h-full object-contain"
        />
      </div>

      <div className="mt-8 flex flex-col sm:flex-row items-center gap-6 w-full justify-between bg-gray-50 p-6 rounded-2xl">
        <div className="flex items-center gap-4">
          <div className="bg-brand-100 p-3 rounded-full">
            <Shirt className="w-6 h-6 text-brand-600" />
          </div>
          <div>
            <p className="text-sm font-medium text-gray-500">AI Recommended Size</p>
            <p className="text-2xl font-bold tracking-tight text-gray-900">{recommendedSize || 'M'}</p>
          </div>
        </div>

        <div className="flex gap-4">
          <button
            onClick={onReset}
            className="flex items-center gap-2 px-6 py-3 rounded-xl border-2 border-gray-200 text-gray-700 font-medium hover:bg-gray-50 hover:border-gray-300 transition-all"
          >
            <RefreshCw className="w-4 h-4" />
            Try Another
          </button>
          <button
            onClick={handleDownload}
            className="flex items-center gap-2 px-6 py-3 rounded-xl bg-brand-600 text-white font-medium hover:bg-brand-700 transition-all shadow-md hover:shadow-lg"
          >
            <Download className="w-4 h-4" />
            Download Result
          </button>
        </div>
      </div>
    </div>
  );
};

export default TryOnResult;
