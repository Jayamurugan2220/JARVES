import { useEffect, useState } from 'react';

interface Agent {
  name: string;
  status: string;
  load: number;
}

const statusColor = (status: string) => {
  switch (status.toLowerCase()) {
    case 'active': return '#00d2ff';
    case 'idle':   return '#00d2ff40';
    case 'error':  return '#ff3c38';
    default:       return '#ffcf33';
  }
};

const AgentStatus = () => {
  const [agents, setAgents] = useState<Agent[]>([
    { name: 'JARVIS',    status: 'Booting', load: 0 },
    { name: 'RESEARCH',  status: 'Idle',    load: 0 },
    { name: 'CODING',    status: 'Idle',    load: 0 },
    { name: 'FILE',      status: 'Standby', load: 0 },
    { name: 'IMAGE',     status: 'Idle',    load: 0 },
    { name: 'VOICE',          status: 'Idle',    load: 0 },
    { name: 'CYBERSECURITY',  status: 'Idle',    load: 0 },
  ]);
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    const poll = async () => {
      try {
        const res = await fetch('http://localhost:8000/api/agents/status');
        if (!res.ok) throw new Error('bad response');
        const data = await res.json();
        setAgents(data.agents);
        setConnected(true);
      } catch {
        setConnected(false);
      }
    };

    poll();
    const interval = setInterval(poll, 3000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="glass flex-1 p-4 overflow-hidden flex flex-col">
      {/* Header */}
      <div className="flex items-center justify-between mb-3">
        <h3 className="text-xs font-bold text-[#00d2ff] uppercase tracking-widest">Active Agents</h3>
        <div className="flex items-center gap-1">
          <div className={`h-2 w-2 rounded-full ${connected ? 'bg-[#00d2ff] animate-pulse' : 'bg-[#ff3c38]'}`} />
          <span className="text-[10px] text-white/40">{connected ? 'LIVE' : 'OFFLINE'}</span>
        </div>
      </div>

      {/* Agent List */}
      <div className="flex flex-col gap-3 overflow-y-auto pr-1">
        {agents.map((agent) => {
          const color = statusColor(agent.status);
          return (
            <div key={agent.name} className="flex items-center justify-between border-b border-[#00d2ff]/10 pb-2">
              <div className="flex items-center gap-3">
                <div
                  className="h-2 w-2 rounded-full flex-shrink-0"
                  style={{ backgroundColor: color, boxShadow: `0 0 8px ${color}` }}
                />
                <div>
                  <div className="text-xs font-bold uppercase tracking-wide">{agent.name}</div>
                  <div className="text-[10px] text-white/40">{agent.status}</div>
                </div>
              </div>
              <div className="text-right">
                <div className="text-[10px] font-mono" style={{ color }}>{agent.load}%</div>
                <div className="mt-1 h-1 w-16 bg-white/5 rounded-full overflow-hidden">
                  <div
                    className="h-full rounded-full transition-all duration-700"
                    style={{ width: `${agent.load}%`, backgroundColor: color }}
                  />
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default AgentStatus;
