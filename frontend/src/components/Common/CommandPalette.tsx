import React, { useState, useEffect } from 'react';
import { Search, Command } from 'lucide-react';

const CommandPalette: React.FC = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [query, setQuery] = useState('');

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault();
        setIsOpen(prev => !prev);
      }
      if (e.key === 'Escape') {
        setIsOpen(false);
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  if (!isOpen) return null;

  const actions = [
    { name: 'Create New Project', icon: <Command size={16} /> },
    { name: 'Open File...', icon: <Search size={16} /> },
    { name: 'Settings', icon: <Command size={16} /> },
    { name: 'Toggle Theme', icon: <Command size={16} /> },
  ].filter(a => a.name.toLowerCase().includes(query.toLowerCase()));

  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-20 bg-black bg-opacity-50">
      <div className="w-full max-w-lg bg-dark-sidebar border border-gray-700 rounded-lg shadow-2xl overflow-hidden">
        <div className="flex items-center px-4 py-3 border-b border-gray-700">
          <Search size={20} className="text-gray-400 mr-2" />
          <input 
            autoFocus
            className="flex-1 bg-transparent border-none outline-none text-white text-lg"
            placeholder="Type a command or search..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
          <span className="text-xs text-gray-500 bg-dark-bg px-1 rounded">ESC</span>
        </div>
        <div className="max-h-96 overflow-auto">
          {actions.map((action, i) => (
            <div key={i} className="flex items-center px-4 py-3 hover:bg-dark-active cursor-pointer">
              <span className="text-gray-400 mr-3">{action.icon}</span>
              <span className="text-white">{action.name}</span>
            </div>
          ))}
          {actions.length === 0 && (
            <div className="px-4 py-8 text-center text-gray-500">
              No results found for "{query}"
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default CommandPalette;
