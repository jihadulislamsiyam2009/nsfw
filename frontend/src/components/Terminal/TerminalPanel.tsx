import React, { useState } from 'react';

const TerminalPanel: React.FC = () => {
  const [history, setHistory] = useState<string[]>(['$ echo "Welcome to the Enterprise IDE Terminal"']);

  return (
    <div className="h-full flex flex-col font-mono text-sm p-2 bg-black text-green-500 overflow-auto">
      <div className="flex-1">
        {history.map((line, i) => (
          <div key={i}>{line}</div>
        ))}
      </div>
      <div className="flex items-center">
        <span className="mr-2">$</span>
        <input 
          className="bg-transparent border-none outline-none flex-1 text-white"
          onKeyDown={(e) => {
            if (e.key === 'Enter') {
              setHistory([...history, `$ ${(e.target as HTMLInputElement).value}`, 'Command output placeholder']);
              (e.target as HTMLInputElement).value = '';
            }
          }}
        />
      </div>
    </div>
  );
};

export default TerminalPanel;
