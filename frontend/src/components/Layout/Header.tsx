import React from 'react';
import { useAuthStore } from '../../store/authStore';
import { LogOut, User as UserIcon } from 'lucide-react';

const Header: React.FC = () => {
  const { logout, user } = useAuthStore();

  return (
    <header className="h-12 bg-dark-header flex items-center justify-between px-4 border-b border-black">
      <div className="flex items-center space-x-2">
        <span className="font-bold text-white">Enterprise IDE</span>
      </div>
      <div className="flex items-center space-x-4">
        <div className="flex items-center space-x-2">
          <UserIcon size={18} />
          <span>{user?.email || 'User'}</span>
        </div>
        <button onClick={logout} className="hover:text-white">
          <LogOut size={18} />
        </button>
      </div>
    </header>
  );
};

export default Header;
