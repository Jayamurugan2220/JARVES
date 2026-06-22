import { useEffect, useState } from 'react';

const MAX_HISTORY = 10;

const SystemStats = () => {
  const [cpu, setCpu] = useState(0);
  const [mem, setMem] = useState(0);
  const [cpuHistory, setCpuHistory] = useState<number[]>(Array(MAX_HISTORY).fill(0));

  useEffect(() => {
    const poll = async () => {
      try {
        const res = await fetch('http://localhost:8000/api/agents/status');
        if (!res.ok) return;
        const data = await res.json();
        const newCpu = data.system.cpu ?? 0;
        const newMem = data.system.memory ?? 0;
        setCpu(newCpu);
        setMem(newMem);
        setCpuHistory(prev => [...prev.slice(-MAX_HISTORY + 1), newCpu]);
      } catch {
        // backend offline – keep last values
      }
    };

    poll();
    const id = setInterval(poll, 3000);
    return () => clearInterval(id);
  }, []);

  const cpuColor = cpu > 80 ? '#ff3c38' : cpu > 50 ? '#ffcf33' : '#00d2ff';
  const memColor = mem > 80 ? '#ff3c38' : mem > 60 ? '#ffcf33' : '#00d2ff';

  return (
    <div className="glass p-4">
      <h3 className="mb-3 text-xs font-bold text-[#00d2ff] uppercase tracking-widest">System Performance</h3>

      <div className="grid grid-cols-2 gap-4">
        {/* CPU */}
        <div>
          <div className="flex justify-between text-[10px] text-white/60 mb-1">
            <span>CPU</span>
            <span style={{ color: cpuColor }}>{cpu.toFixed(0)}%</span>
          </div>
          {/* Sparkline */}
          <div className="h-20 w-full flex items-end gap-[2px]">
            {cpuHistory.map((h, i) => (
              <div
                key={i}
                className="flex-1 rounded-sm transition-all duration-500"
                style={{
                  height: `${Math.max(4, h)}%`,
                  backgroundColor: cpuColor,
                  opacity: 0.3 + (i / MAX_HISTORY) * 0.7
                }}
              />
            ))}
          </div>
        </div>

        {/* Memory */}
        <div>
          <div className="flex justify-between text-[10px] text-white/60 mb-1">
            <span>MEMORY</span>
            <span style={{ color: memColor }}>{mem.toFixed(0)}%</span>
          </div>
          <div className="flex flex-col gap-2 mt-2">
            <div className="text-[10px] text-white/40 uppercase">RAM Usage</div>
            <div className="h-2 w-full bg-white/5 rounded-full overflow-hidden">
              <div
                className="h-full rounded-full transition-all duration-700"
                style={{
                  width: `${mem}%`,
                  background: `linear-gradient(90deg, #00d2ff, ${memColor})`
                }}
              />
            </div>
            <div className="h-8 w-full flex items-end gap-[2px] mt-1 opacity-40">
              {Array.from({ length: 8 }).map((_, i) => (
                <div
                  key={i}
                  className="flex-1 rounded-sm"
                  style={{ height: `${20 + Math.sin(i * 1.3) * 10}px`, backgroundColor: memColor }}
                />
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SystemStats;
