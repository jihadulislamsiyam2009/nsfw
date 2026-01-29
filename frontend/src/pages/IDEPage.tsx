import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import Editor from '@monaco-editor/react';
import FileTree from '../components/Editor/FileTree';
import TerminalPanel from '../components/Terminal/TerminalPanel';
import PreviewPanel from '../components/Preview/PreviewPanel';
import AIChatSidebar from '../components/AI/AIChatSidebar';

const IDEPage: React.FC = () => {
  const { projectId } = useParams<{ projectId: string }>();
  const [selectedFile, setSelectedFile] = useState<any>(null);
  const [code, setCode] = useState<string>('');

  const handleEditorChange = (value: string | undefined) => {
    if (value !== undefined) {
      setCode(value);
      // TODO: Debounced auto-save
    }
  };

  return (
    <div className="flex h-full">
      <div className="w-64 border-r border-black bg-dark-sidebar overflow-auto">
        <FileTree projectId={projectId} onFileSelect={setSelectedFile} />
      </div>
      <div className="flex-1 flex flex-col min-w-0">
        <div className="flex-1 relative">
          <Editor
            height="100%"
            defaultLanguage="javascript"
            theme="vs-dark"
            value={code}
            onChange={handleEditorChange}
            options={{
              minimap: { enabled: false },
              fontSize: 14,
              automaticLayout: true,
            }}
          />
        </div>
        <div className="h-64 border-t border-black bg-dark-bg">
          <TerminalPanel />
        </div>
      </div>
      <div className="w-96 border-l border-black bg-dark-sidebar flex flex-col">
        <div className="flex-1 border-b border-black">
          <PreviewPanel />
        </div>
        <div className="h-1/2">
          <AIChatSidebar />
        </div>
      </div>
    </div>
  );
};

export default IDEPage;
