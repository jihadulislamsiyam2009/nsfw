import React from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Code, Settings, Share2, Box, Database, Terminal } from 'lucide-react';

const Sidebar: React.FC = () => {
  return (
    <aside className="w-12 bg-dark-sidebar flex flex-col items-center py-4 space-y-6 border-r border-black">
      <NavLink to="/" className={({ isActive }) => isActive ? 'text-white' : 'text-gray-500 hover:text-white'}>
        <LayoutDashboard size={24} />
      </NavLink>
      <NavLink to="/ide" className={({ isActive }) => isActive ? 'text-white' : 'text-gray-500 hover:text-white'}>
        <Code size={24} />
      </NavLink>
      <NavLink to="/database" className={({ isActive }) => isActive ? 'text-white' : 'text-gray-500 hover:text-white'}>
        <Database size={24} />
      </NavLink>
      <NavLink to="/marketplace" className={({ isActive }) => isActive ? 'text-white' : 'text-gray-500 hover:text-white'}>
        <Box size={24} />
      </NavLink>
      <div className="flex-1" />
      <button className="text-gray-500 hover:text-white">
        <Settings size={24} />
      </button>
    </aside>
  );
};

export default Sidebar;
