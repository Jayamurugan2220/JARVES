import { useState, useEffect, useRef } from 'react';
import PermissionDialog from './PermissionDialog';

const InteractionHub = () => {
  const [input, setInput] = useState('');
  const [status, setStatus] = useState('LISTENING...');
  const [latestResponse, setLatestResponse] = useState('');
  const [pendingTask, setPendingTask] = useState<string | null>(null);
  const ws = useRef<WebSocket | null>(null);

  useEffect(() => {
    // Connect to FastAPI WebSocket
    ws.current = new WebSocket('ws://localhost:8000/ws/jarvis');
    
    ws.current.onopen = () => {
      setStatus('CONNECTED TO CORE');
    };
    
    ws.current.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.status === 'processing') {
          setStatus('THINKING...');
        } else if (data.status === 'pending_permission') {
          setStatus('AWAITING AUTHORISATION');
          setPendingTask(data.data?.requested_task ?? data.message ?? 'Unknown action');
        } else {
          setStatus('IDLE');
          if (data.message) setLatestResponse(data.message);
        }
      } catch {
        setLatestResponse(event.data);
      }
    };

    ws.current.onerror = () => {
      setStatus('CONNECTION ERROR');
    };

    ws.current.onclose = () => {
      setStatus('OFFLINE');
    };

    return () => {
      ws.current?.close();
    };
  }, []);

  const handleExecute = () => {
    if (input.trim() && ws.current?.readyState === WebSocket.OPEN) {
      ws.current.send(input);
      setStatus('PROCESSING...');
      setInput('');
    }
  };

  const handleAllow = () => {
    if (pendingTask && ws.current?.readyState === WebSocket.OPEN) {
      ws.current.send(JSON.stringify({ task: pendingTask, user_confirmed: true }));
    }
    setPendingTask(null);
    setStatus('PROCESSING...');
  };

  const handleDeny = () => {
    setLatestResponse('Action denied by user. Standing by, Sir.');
    setPendingTask(null);
    setStatus('IDLE');
  };

  return (
    <div className="glass flex h-full flex-col p-4 relative overflow-hidden">
      {pendingTask && <PermissionDialog task={pendingTask} onAllow={handleAllow} onDeny={handleDeny} />}
      {/* Background Waveform Representation */}
      <div className="absolute inset-0 flex items-center justify-center opacity-20 pointer-events-none">
        <div className="flex items-center gap-1">
          {[...Array(40)].map((_, i) => (
            <div 
              key={i}
              className="w-1 bg-[#00d2ff] rounded-full animate-pulse"
              style={{ 
                height: `${Math.random() * 40 + 5}px`,
                animationDelay: `${i * 0.1}s`
              }}
            ></div>
          ))}
        </div>
      </div>

      <div className="z-10 flex flex-col justify-between h-full">
        <div className="flex items-start justify-between">
          <div>
            <div className="text-[10px] font-bold text-[#00d2ff] uppercase mb-1">Status</div>
            <div className="text-xs font-bold text-[#ffcf33] animate-pulse">{status}</div>
          </div>
          <div className="h-10 w-10 flex items-center justify-center rounded-full border border-[#00d2ff]/20 bg-[#00d2ff]/5 cursor-pointer hover:bg-[#00d2ff]/20 transition-all">
            <svg viewBox="0 0 24 24" className="h-5 w-5 fill-[#00d2ff]">
              <path d="M12 14c1.66 0 3-1.34 3-3V5c0-1.66-1.34-3-3-3S9 3.34 9 5v6c0 1.66 1.34 3 3 3z" />
              <path d="M17 11c0 2.76-2.24 5-5 5s-5-2.24-5-5H5c0 3.53 2.61 6.43 6 6.92V21h2v-3.08c3.39-.49 6-3.39 6-6.92h-2z" />
            </svg>
          </div>
        </div>
        
        {latestResponse && (
          <div className="my-2 p-2 bg-[#00d2ff]/10 border-l-2 border-[#00d2ff] text-sm text-white/90 italic overflow-y-auto max-h-24">
            {latestResponse}
          </div>
        )}

        <div className="mt-4 flex items-center gap-4">
          <div className="flex-1 relative">
            <input 
              type="text" 
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleExecute()}
              placeholder="Enter Command or initialize Voice Override..."
              className="w-full bg-black/40 border border-[#00d2ff]/30 rounded px-4 py-2 text-sm text-[#00d2ff] focus:outline-none focus:border-[#00d2ff] placeholder:text-[#00d2ff]/30 font-mono"
            />
            <div className="absolute right-3 top-1/2 -translate-y-1/2 text-[10px] text-[#00d2ff]/40">ENTER</div>
          </div>
          <button 
            onClick={handleExecute}
            className="px-6 py-2 bg-[#00d2ff]/10 border border-[#00d2ff]/50 rounded text-[#00d2ff] text-xs font-bold hover:bg-[#00d2ff]/20 transition-all uppercase tracking-widest"
          >
            Execute
          </button>
        </div>
      </div>
    </div>
  );
};

export default InteractionHub;
