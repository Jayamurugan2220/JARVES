import { useState, useEffect } from 'react';
import './App.css';
import Dashboard from './components/Dashboard';

function App() {
  const [isBooting, setIsBooting] = useState(true);

  useEffect(() => {
    const timer = setTimeout(() => {
      setIsBooting(false);
    }, 3000);
    return () => clearTimeout(timer);
  }, []);

  if (isBooting) {
    return (
      <div className="flex h-screen w-screen items-center justify-center bg-[#050a10]">
        <div className="text-center">
          <div className="mb-4 h-24 w-24 animate-spin rounded-full border-b-2 border-t-2 border-[#00d2ff]"></div>
          <h1 className="font-orbitron animate-pulse text-[#00d2ff]">System Initializing...</h1>
          <p className="mt-2 text-sm text-[#00d2ff]/60">Authenticating User: TONY STARK</p>
        </div>
      </div>
    );
  }

  return (
    <div className="h-screen w-screen overflow-hidden bg-[#050a10] text-[#e0f2f1] hologram">
      <div className="scanline"></div>
      <Dashboard />
    </div>
  );
}

export default App;
