import React from 'react';
import { RefreshCw, ExternalLink, Smartphone, Tablet, Monitor } from 'lucide-react';

const PreviewPanel: React.FC = () => {
  return (
    <div className="h-full flex flex-col bg-white">
      <div className="h-8 bg-gray-100 flex items-center justify-between px-2 border-b border-gray-300">
        <div className="flex items-center space-x-2">
          <RefreshCw size={14} className="text-gray-600 cursor-pointer" />
          <div className="bg-white border border-gray-300 px-2 py-0.5 rounded text-xs text-gray-800 w-48 truncate">
            http://localhost:3000
          </div>
        </div>
        <div className="flex items-center space-x-2">
          <Smartphone size={14} className="text-gray-600 cursor-pointer" />
          <Tablet size={14} className="text-gray-600 cursor-pointer" />
          <Monitor size={14} className="text-blue-600 cursor-pointer" />
          <ExternalLink size={14} className="text-gray-600 cursor-pointer ml-2" />
        </div>
      </div>
      <div className="flex-1 bg-gray-50 flex items-center justify-center text-gray-400">
        <div className="text-center">
          <p className="text-sm">Preview will appear here</p>
          <p className="text-xs">Start a development server to see it live</p>
        </div>
      </div>
    </div>
  );
};

export default PreviewPanel;
