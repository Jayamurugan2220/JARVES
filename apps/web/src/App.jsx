import { useState, useEffect, useRef } from 'react';
import './index.css';

function App() {
  const [metrics, setMetrics] = useState({ cpu: 0, memory: 0 });
  const [agents, setAgents] = useState([]);
  const [messages, setMessages] = useState([
    { role: 'jarvis', text: 'System Core Active. Awaiting input...' }
  ]);
  const [input, setInput] = useState('');
  const [isConnected, setIsConnected] = useState(false);
  const [isThinking, setIsThinking] = useState(false);
  const [thinkingStage, setThinkingStage] = useState('');
  const ws = useRef(null);
  const chatHistoryRef = useRef(null);
  const [language, setLanguage] = useState('auto');

  const languageOptions = [
    { code: 'auto', label: '🌐 Auto Detect' },
    { code: 'hi-IN', label: '🇮🇳 हिन्दी (Hindi)' },
    { code: 'ta-IN', label: '🇮🇳 தமிழ் (Tamil)' },
    { code: 'te-IN', label: '🇮🇳 తెలుగు (Telugu)' },
    { code: 'kn-IN', label: '🇮🇳 ಕನ್ನಡ (Kannada)' },
    { code: 'ml-IN', label: '🇮🇳 മലയാളം (Malayalam)' },
    { code: 'bn-IN', label: '🇮🇳 বাংলা (Bengali)' },
    { code: 'mr-IN', label: '🇮🇳 मराठी (Marathi)' },
    { code: 'gu-IN', label: '🇮🇳 ગુજરાતી (Gujarati)' },
    { code: 'pa-IN', label: '🇮🇳 ਪੰਜਾਬੀ (Punjabi)' },
    { code: 'en-IN', label: '🇬🇧 English' },
  ];

  // Auto-scroll chat
  useEffect(() => {
    if (chatHistoryRef.current) {
      chatHistoryRef.current.scrollTop = chatHistoryRef.current.scrollHeight;
    }
  }, [messages, isThinking, thinkingStage]);

  // Fetch metrics & agents
  useEffect(() => {
    const fetchStatus = async () => {
      try {
        const res = await fetch('http://localhost:8000/api/agents/status');
        const data = await res.json();
        setMetrics(data.system);
        setAgents(data.agents);
      } catch (err) {
        console.error("Failed to fetch status:", err);
      }
    };
    
    fetchStatus();
    const interval = setInterval(fetchStatus, 3000);
    return () => clearInterval(interval);
  }, []);

  // WebSocket Connection
  useEffect(() => {
    connectWebSocket();
    return () => {
      if (ws.current) ws.current.close();
    };
  }, []);

  const connectWebSocket = () => {
    ws.current = new WebSocket('ws://localhost:8000/ws/jarvis');
    
    ws.current.onopen = () => setIsConnected(true);
    ws.current.onclose = () => {
      setIsConnected(false);
      setTimeout(connectWebSocket, 3000);
    };
    
    ws.current.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);

        // Handle intermediate status updates → show as loading animation
        if (data.type === 'status_update') {
          setIsThinking(true);
          setThinkingStage(data.message || 'Processing...');
          return;
        }

        // Handle the final response → stop loading, display reply
        if (data.type === 'final_response' || data.content || data.message) {
          setIsThinking(false);
          setThinkingStage('');

          if (data.data && data.data.audio_url) {
            const audio = new Audio(data.data.audio_url);
            audio.play().catch(err => console.error("Audio playback error:", err));
          }

          setMessages(prev => [
            ...prev,
            { role: 'jarvis', text: data.message || data.content || data.response || "Task completed." }
          ]);
        }
      } catch(e) {
        setIsThinking(false);
        setThinkingStage('');
        setMessages(prev => [...prev, { role: 'jarvis', text: event.data }]);
      }
    };
  };

  const handleSend = (e) => {
    e.preventDefault();
    if (!input.trim() || !ws.current) return;
    
    setMessages(prev => [...prev, { role: 'user', text: input }]);
    setIsThinking(true);
    setThinkingStage('Connecting to JARVIS Core...');
    ws.current.send(JSON.stringify({ task: input, language: language }));
    setInput('');
  };

  return (
    <div className="app-container">
      {/* Header */}
      <header className="header glass-panel">
        <div>
          <h1 className="text-gradient">JARVIS</h1>
          <p style={{ color: 'var(--text-secondary)' }}>AI Personal Operating System</p>
        </div>

        <select
          className="language-selector"
          value={language}
          onChange={(e) => setLanguage(e.target.value)}
        >
          {languageOptions.map(opt => (
            <option key={opt.code} value={opt.code}>{opt.label}</option>
          ))}
        </select>
        
        <div className="metrics-container">
          <div className="metric-card">
            <span className="metric-value">{metrics.cpu.toFixed(1)}%</span>
            <span className="metric-label">CPU Load</span>
          </div>
          <div className="metric-card">
            <span className="metric-value">{metrics.memory.toFixed(1)}%</span>
            <span className="metric-label">Memory</span>
          </div>
        </div>
      </header>

      {/* Sidebar - Agents */}
      <aside className="sidebar glass-panel">
        <h2 style={{ marginBottom: '1rem' }} className="text-gradient">Agent Network</h2>
        
        {agents.length === 0 ? (
           <p style={{color: 'var(--text-secondary)'}}>Connecting to Core...</p>
        ) : (
          agents.map((agent, i) => (
            <div key={i} className="agent-card">
              <div className="agent-info">
                <span className={`status-dot ${agent.status === 'Active' ? 'status-active' : 'status-idle'}`}></span>
                <span className="agent-name">{agent.name}</span>
              </div>
              <span style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>
                {agent.status}
              </span>
            </div>
          ))
        )}
      </aside>

      {/* Main Content - Chat Terminal */}
      <main className="main-content">
        <div className="chat-terminal glass-panel">
          <div className="chat-history" ref={chatHistoryRef}>
            {messages.map((msg, i) => (
              <div key={i} className={`message ${msg.role === 'user' ? 'message-user' : 'message-jarvis'}`}>
                {msg.text}
              </div>
            ))}

            {/* Thinking / Loading indicator */}
            {isThinking && (
              <div className="thinking-container">
                <div className="thinking-orb">
                  <div className="thinking-ring thinking-ring-1"></div>
                  <div className="thinking-ring thinking-ring-2"></div>
                  <div className="thinking-ring thinking-ring-3"></div>
                  <div className="thinking-core"></div>
                </div>
                <span className="thinking-label">{thinkingStage}</span>
              </div>
            )}
          </div>
          
          <form className="chat-input-container" onSubmit={handleSend}>
            <input 
              type="text" 
              className="chat-input" 
              placeholder={isConnected ? "Enter a command for JARVIS..." : "Connecting to core..."} 
              value={input}
              onChange={(e) => setInput(e.target.value)}
              disabled={!isConnected}
            />
            <button type="submit" className="send-btn" disabled={!isConnected || isThinking}>
              {isThinking ? '...' : 'SEND'}
            </button>
          </form>
        </div>
      </main>
    </div>
  );
}

export default App;
