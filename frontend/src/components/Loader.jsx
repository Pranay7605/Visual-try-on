import React from 'react';
import { Loader2 } from 'lucide-react';

const Loader = ({ message = "Processing your virtual try-on..." }) => {
  return (
    <div className="flex flex-col items-center justify-center p-12 glass rounded-2xl">
      <div className="relative w-24 h-24 mb-6">
        <div className="absolute inset-0 border-4 border-brand-100 rounded-full"></div>
        <div className="absolute inset-0 border-4 border-brand-500 rounded-full border-t-transparent animate-spin"></div>
        <Loader2 className="absolute inset-0 m-auto text-brand-600 w-8 h-8 animate-pulse" />
      </div>
      <h3 className="text-xl font-semibold text-gray-800 tracking-tight">{message}</h3>
      <p className="text-sm text-gray-500 mt-2 text-center max-w-sm">
        Our Generative AI is spinning up. It is currently segmenting the garment, calculating realistic lighting, and recreating natural fabric wrinkles. 
      </p>
      <p className="text-xs text-brand-600 font-medium mt-3 bg-brand-50 px-3 py-1 rounded-full">
        This photorealistic process can take 20-40 seconds...
      </p>
    </div>
  );
};

export default Loader;
