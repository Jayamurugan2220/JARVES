interface PermissionDialogProps {
  task: string;
  onAllow: () => void;
  onDeny: () => void;
}

const PermissionDialog = ({ task, onAllow, onDeny }: PermissionDialogProps) => {
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 backdrop-blur-sm">
      <div className="glass border border-[#ffcf33]/50 max-w-md w-full mx-4 p-6 rounded-lg shadow-2xl animate-pulse-once">
        {/* Header */}
        <div className="flex items-center gap-3 mb-4">
          {/* Warning icon */}
          <div className="flex-shrink-0 h-10 w-10 rounded-full bg-[#ffcf33]/10 border border-[#ffcf33]/40 flex items-center justify-center">
            <svg viewBox="0 0 24 24" className="h-5 w-5 fill-[#ffcf33]">
              <path d="M1 21h22L12 2 1 21zm12-3h-2v-2h2v2zm0-4h-2v-4h2v4z"/>
            </svg>
          </div>
          <div>
            <div className="text-sm font-bold text-[#ffcf33] uppercase tracking-widest">Permission Required</div>
            <div className="text-[10px] text-white/40">JARVIS is requesting system access</div>
          </div>
        </div>

        {/* Task description */}
        <div className="bg-black/40 border border-[#00d2ff]/20 rounded p-3 mb-5 font-mono text-xs text-[#00d2ff]">
          {task}
        </div>

        {/* Actions */}
        <div className="flex gap-3">
          <button
            onClick={onDeny}
            className="flex-1 py-2 border border-[#ff3c38]/50 text-[#ff3c38] text-xs font-bold rounded uppercase tracking-widest hover:bg-[#ff3c38]/10 transition-all"
          >
            Deny
          </button>
          <button
            onClick={onAllow}
            className="flex-1 py-2 bg-[#00d2ff]/10 border border-[#00d2ff]/50 text-[#00d2ff] text-xs font-bold rounded uppercase tracking-widest hover:bg-[#00d2ff]/20 transition-all"
          >
            Authorise
          </button>
        </div>
      </div>
    </div>
  );
};

export default PermissionDialog;
