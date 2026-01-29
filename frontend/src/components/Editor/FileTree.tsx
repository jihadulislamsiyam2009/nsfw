import React, { useState, useEffect } from 'react';
import { Folder, File, ChevronRight, ChevronDown, Plus, Trash } from 'lucide-react';

interface FileTreeProps {
  projectId?: string;
  onFileSelect: (file: any) => void;
}

const FileTree: React.FC<FileTreeProps> = ({ projectId, onFileSelect }) => {
  const [files, setFiles] = useState<any[]>([]);

  // Mock data for now
  useEffect(() => {
    setFiles([
      { id: 1, name: 'src', type: 'folder', children: [
        { id: 2, name: 'App.tsx', type: 'file' },
        { id: 3, name: 'index.ts', type: 'file' },
      ]},
      { id: 4, name: 'package.json', type: 'file' },
    ]);
  }, [projectId]);

  const renderItem = (item: any) => (
    <div key={item.id} className="pl-4">
      <div 
        className="flex items-center py-1 px-2 hover:bg-dark-active cursor-pointer rounded"
        onClick={() => item.type === 'file' && onFileSelect(item)}
      >
        {item.type === 'folder' ? <Folder size={16} className="mr-2 text-blue-400" /> : <File size={16} className="mr-2 text-gray-400" />}
        <span className="text-sm">{item.name}</span>
      </div>
      {item.children && (
        <div className="ml-2 border-l border-gray-700">
          {item.children.map(renderItem)}
        </div>
      )}
    </div>
  );

  return (
    <div className="p-2">
      <div className="flex items-center justify-between mb-2 px-2">
        <span className="text-xs font-bold uppercase text-gray-500">Files</span>
        <Plus size={14} className="cursor-pointer hover:text-white" />
      </div>
      {files.map(renderItem)}
    </div>
  );
};

export default FileTree;
