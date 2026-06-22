import React from 'react';
import JarvisCore from './JarvisCore';
import AgentStatus from './AgentStatus';
import SystemStats from './SystemStats';
import InteractionHub from './InteractionHub';
import WidgetGrid from './WidgetGrid';

const Dashboard: React.FC = () => {
  return (
    <div className="relative grid h-screen w-screen grid-cols-12 grid-rows-12 gap-4 p-6">
      {/* Top Header */}
      <header className="col-span-12 flex items-center justify-between border-b border-[#00d2ff]/20 pb-2">
        <div className="flex items-center gap-4">
          <h1 className="text-2xl font-bold text-[#00d2ff] glow-text">JARVIS</h1>
          <div className="h-4 w-px bg-[#00d2ff]/20"></div>
          <span className="text-sm text-[#00d2ff]/60">v2.0.4 - MARK 85</span>
        </div>
        <div className="flex items-center gap-6 text-sm text-[#00d2ff]/80">
          <div>MALIBU, CA: 72°F</div>
          <div>JUNE 11, 2026</div>
        </div>
      </header>

      {/* Left Column: Agents & Stats */}
      <aside className="col-span-3 row-span-10 flex flex-col gap-4 overflow-hidden">
        <AgentStatus />
        <SystemStats />
      </aside>

      {/* Central Area: Core Visualizer */}
      <main className="col-span-6 row-span-7 flex items-center justify-center">
        <JarvisCore />
      </main>

      {/* Right Column: Widgets */}
      <aside className="col-span-3 row-span-10 flex flex-col gap-4 overflow-hidden">
        <WidgetGrid />
      </aside>

      {/* Bottom Area: Interaction */}
      <footer className="col-span-6 col-start-4 row-span-3 mt-4">
        <InteractionHub />
      </footer>
      
      {/* Decorative corners */}
      <div className="absolute top-0 left-0 h-16 w-16 border-l-2 border-t-2 border-[#00d2ff]/40"></div>
      <div className="absolute top-0 right-0 h-16 w-16 border-r-2 border-t-2 border-[#00d2ff]/40"></div>
      <div className="absolute bottom-0 left-0 h-16 w-16 border-l-2 border-b-2 border-[#00d2ff]/40"></div>
      <div className="absolute bottom-0 right-0 h-16 w-16 border-r-2 border-b-2 border-[#00d2ff]/40"></div>
    </div>
  );
};

export default Dashboard;
