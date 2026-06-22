import React from 'react';

const WidgetGrid: React.FC = () => {
  return (
    <div className="flex flex-col gap-4 flex-1">
      {/* Calendar Widget */}
      <div className="glass p-4">
        <h3 className="mb-2 text-[10px] font-bold text-[#00d2ff]">CALENDAR / REMINDERS</h3>
        <div className="flex flex-col gap-2">
          <div className="flex items-center gap-3 border-l-2 border-[#ffcf33] bg-[#ffcf33]/5 p-2">
            <div className="text-[10px] text-white/40">14:00</div>
            <div className="text-xs uppercase">Board Meeting - Stark Ind.</div>
          </div>
          <div className="flex items-center gap-3 border-l-2 border-[#00d2ff] bg-[#00d2ff]/5 p-2">
            <div className="text-[10px] text-white/40">16:30</div>
            <div className="text-xs uppercase">Suit Calibration - Mark 85</div>
          </div>
        </div>
      </div>

      {/* News Widget */}
      <div className="glass p-4 flex-1 overflow-hidden flex flex-col">
        <h3 className="mb-2 text-[10px] font-bold text-[#00d2ff]">GLOBAL NEWS FEED</h3>
        <div className="flex flex-col gap-3 overflow-y-auto pr-1">
          {[
            { title: 'New Arc Reactor design increases efficiency by 12%', source: 'Tech Daily', time: '2h ago' },
            { title: 'Global security protocols updated by SHIELD', source: 'Security Weekly', time: '4h ago' },
            { title: 'NASA confirms Martian water presence', source: 'Science News', time: '6h ago' },
            { title: 'Quantum computing breakthroughs in Wakanda', source: 'Int. Journal', time: '12h ago' },
          ].map((news, i) => (
            <div key={i} className="group cursor-pointer">
              <div className="text-[10px] text-[#00d2ff] group-hover:text-white transition-colors">{news.title}</div>
              <div className="mt-1 flex justify-between text-[8px] text-white/30 uppercase">
                <span>{news.source}</span>
                <span>{news.time}</span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Memory Insights */}
      <div className="glass p-4 h-32">
        <h3 className="mb-2 text-[10px] font-bold text-[#00d2ff]">MEMORY INSIGHTS</h3>
        <div className="flex items-center justify-between text-[10px] text-white/40 mb-2">
          <span>ENTITIES TRACKED</span>
          <span className="text-[#00d2ff]">5,204</span>
        </div>
        <div className="flex items-center justify-between text-[10px] text-white/40">
          <span>RAG CONTEXT ACCURACY</span>
          <span className="text-[#00d2ff]">98.2%</span>
        </div>
        <div className="mt-3 h-1 w-full bg-white/5 rounded-full overflow-hidden">
          <div className="h-full bg-[#00d2ff] animate-pulse" style={{ width: '92%' }}></div>
        </div>
      </div>
    </div>
  );
};

export default WidgetGrid;
