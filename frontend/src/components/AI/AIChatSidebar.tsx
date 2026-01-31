import React, { useState } from 'react';
import { Send, Bot, User } from 'lucide-react';

const AIChatSidebar: React.FC = () => {
  const [messages, setMessages] = useState<any[]>([
    { role: 'ai', content: 'Hello! I am your AI coding assistant. How can I help you today?' }
  ]);
  const [input, setInput] = useState('');

  const handleSend = () => {
    if (!input.trim()) return;
    setMessages([...messages, { role: 'user', content: input }]);
    setInput('');
    // Mock response
    setTimeout(() => {
      setMessages(prev => [...prev, { role: 'ai', content: 'I am processing your request...' }]);
    }, 500);
  };

  return (
    <div className="h-full flex flex-col bg-dark-sidebar border-t border-black">
      <div className="p-2 border-b border-black flex items-center">
        <Bot size={18} className="mr-2 text-purple-400" />
        <span className="text-sm font-bold">AI Assistant</span>
      </div>
      <div className="flex-1 overflow-auto p-4 space-y-4">
        {messages.map((msg, i) => (
          <div key={i} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-[80%] p-2 rounded text-sm ${msg.role === 'user' ? 'bg-blue-600' : 'bg-dark-active'}`}>
              {msg.content}
            </div>
          </div>
        ))}
      </div>
      <div className="p-2 border-t border-black flex items-center space-x-2">
        <input 
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
          className="flex-1 bg-dark-bg border border-gray-700 rounded px-2 py-1 text-sm outline-none focus:border-purple-500"
          placeholder="Ask AI anything..."
        />
        <button onClick={handleSend} className="p-1 text-purple-400 hover:text-purple-300">
          <Send size={18} />
        </button>
      </div>
    </div>
  );
};

export default AIChatSidebar;
