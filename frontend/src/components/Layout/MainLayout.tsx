import React from 'react';
import { Outlet } from 'react-router-dom';
import Header from './Header';
import Sidebar from './Sidebar';
import CommandPalette from '../Common/CommandPalette';

const MainLayout: React.FC = () => {
  return (
    <div className="flex flex-col h-screen bg-dark-bg text-dark-text">
      <Header />
      <div className="flex flex-1 overflow-hidden">
        <Sidebar />
        <main className="flex-1 overflow-auto">
          <Outlet />
        </main>
      </div>
      <CommandPalette />
    </div>
  );
};

export default MainLayout;
