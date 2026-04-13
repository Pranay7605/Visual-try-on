import React, { useRef, useState } from 'react';
import { UploadCloud, Image as ImageIcon, X } from 'lucide-react';

const ImageUpload = ({ label, onFileSelect, preview, onClear }) => {
  const [isDragging, setIsDragging] = useState(false);
  const fileInputRef = useRef(null);

  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = (e) => {
    e.preventDefault();
    setIsDragging(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      onFileSelect(e.dataTransfer.files[0]);
    }
  };

  const handleChange = (e) => {
    if (e.target.files && e.target.files.length > 0) {
      onFileSelect(e.target.files[0]);
    }
  };

  return (
    <div className="w-full flex justify-center flex-col items-center">
      <h3 className="text-lg font-medium text-gray-800 mb-3">{label}</h3>
      
      {!preview ? (
        <div
          className={`w-full h-64 border-2 border-dashed rounded-2xl flex flex-col items-center justify-center cursor-pointer transition-all ${
            isDragging ? 'border-brand-500 bg-brand-50 scale-[1.02]' : 'border-gray-200 bg-white hover:bg-gray-50 hover:border-gray-300'
          }`}
          onDragOver={handleDragOver}
          onDragLeave={handleDragLeave}
          onDrop={handleDrop}
          onClick={() => fileInputRef.current?.click()}
        >
          <div className="bg-brand-100 p-4 rounded-full mb-4">
            <UploadCloud className="w-8 h-8 text-brand-600" />
          </div>
          <p className="text-sm font-medium text-gray-700">Click to upload or drag & drop</p>
          <p className="text-xs text-gray-500 mt-2">SVG, PNG, JPG or GIF (max. 800x400px)</p>
          <input
            type="file"
            className="hidden"
            ref={fileInputRef}
            onChange={handleChange}
            accept="image/*"
          />
        </div>
      ) : (
        <div className="w-full h-64 relative rounded-2xl overflow-hidden shadow-md group">
          <img src={preview} alt="Preview" className="w-full h-full object-cover" />
          <div className="absolute inset-0 bg-black bg-opacity-0 group-hover:bg-opacity-40 transition-all flex items-center justify-center">
            <button
              onClick={onClear}
              className="bg-white text-gray-800 p-2 rounded-full opacity-0 group-hover:opacity-100 transform scale-90 group-hover:scale-100 transition-all shadow-lg hover:bg-gray-100"
            >
              <X className="w-5 h-5" />
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default ImageUpload;
