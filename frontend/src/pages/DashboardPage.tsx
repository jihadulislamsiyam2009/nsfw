import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Plus, Code, Calendar, User } from 'lucide-react';

const DashboardPage: React.FC = () => {
  const navigate = useNavigate();
  const [projects, setProjects] = useState<any[]>([
    { id: 1, name: 'My React App', description: 'A starter react project', updated_at: '2023-10-27' },
    { id: 2, name: 'Python API', description: 'FastAPI backend', updated_at: '2023-10-25' },
  ]);

  return (
    <div className="p-8 max-w-6xl mx-auto">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-white">Your Projects</h1>
        <button className="flex items-center space-x-2 bg-blue-600 hover:bg-blue-500 text-white px-4 py-2 rounded font-bold transition">
          <Plus size={20} />
          <span>New Project</span>
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {projects.map(project => (
          <div 
            key={project.id}
            onClick={() => navigate(`/ide/${project.id}`)}
            className="bg-dark-sidebar border border-gray-800 p-6 rounded-lg hover:border-blue-500 cursor-pointer transition group"
          >
            <div className="flex items-center justify-between mb-4">
              <Code size={24} className="text-blue-400 group-hover:text-blue-300" />
              <div className="text-xs text-gray-500 flex items-center">
                <Calendar size={12} className="mr-1" />
                {project.updated_at}
              </div>
            </div>
            <h3 className="text-xl font-bold text-white mb-2">{project.name}</h3>
            <p className="text-gray-400 text-sm line-clamp-2 mb-4">{project.description}</p>
            <div className="flex items-center text-xs text-gray-500">
              <User size={12} className="mr-1" />
              <span>Owner</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default DashboardPage;
