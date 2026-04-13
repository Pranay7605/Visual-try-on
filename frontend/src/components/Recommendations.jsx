import React, { useState, useEffect } from 'react';
import { Tag, Sparkles } from 'lucide-react';

const Recommendations = () => {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch recommendations on mount
    const fetchRecs = async () => {
      try {
        const res = await fetch('/api/recommendations?gender=unisex&occasion=casual&weather=warm');
        if (res.ok) {
          const data = await res.json();
          setItems(data.recommendations || []);
        }
      } catch (err) {
        console.error('Failed to fetch recommendations', err);
      } finally {
        setLoading(false);
      }
    };
    fetchRecs();
  }, []);

  if (loading) return null;
  if (items.length === 0) return null;

  return (
    <div className="w-full max-w-4xl mx-auto mt-16 px-4">
      <div className="flex items-center gap-2 mb-6">
        <Sparkles className="w-5 h-5 text-brand-600" />
        <h2 className="text-2xl font-bold text-gray-900 tracking-tight">Today's Trending Fits</h2>
      </div>
      
      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6">
        {items.map(item => (
          <div key={item.id} className="bg-white rounded-2xl overflow-hidden shadow-sm border border-gray-100 hover:shadow-md transition-shadow group cursor-pointer">
            <div className="h-48 overflow-hidden relative">
              <img 
                src={item.image} 
                alt={item.name} 
                className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
              />
              <div className="absolute top-3 left-3 bg-white/90 backdrop-blur text-xs font-semibold px-2 py-1 rounded-md text-gray-800">
                {item.type}
              </div>
            </div>
            <div className="p-4">
              <h3 className="font-semibold text-gray-900 text-lg mb-1">{item.name}</h3>
              <div className="flex gap-2 flex-wrap">
                <span className="inline-flex items-center gap-1 text-xs text-brand-700 bg-brand-50 px-2 py-1 rounded-full">
                  <Tag className="w-3 h-3" />
                  {item.occasion}
                </span>
                <span className="inline-flex items-center gap-1 text-xs text-gray-600 bg-gray-100 px-2 py-1 rounded-full">
                  {item.weather}
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Recommendations;
