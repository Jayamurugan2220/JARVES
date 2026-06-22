import React, { useEffect, useRef } from 'react';
import mermaid from 'mermaid';

mermaid.initialize({
  startOnLoad: true,
  theme: 'dark',
  securityLevel: 'loose',
  themeVariables: {
    primaryColor: '#00d2ff',
    primaryTextColor: '#fff',
    primaryBorderColor: '#00d2ff',
    lineColor: '#00d2ff',
    secondaryColor: '#ffcf33',
    tertiaryColor: '#ff3c38',
  }
});

interface DiagramViewerProps {
  chart: string;
}

const DiagramViewer: React.FC<DiagramViewerProps> = ({ chart }) => {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (ref.current && chart) {
      mermaid.render('mermaid-chart', chart).then((result: any) => {
        if (ref.current) {
          ref.current.innerHTML = result.svg;
        }
      });
    }
  }, [chart]);

  return (
    <div className="glass h-full w-full overflow-auto p-4 flex items-center justify-center">
      <div ref={ref} className="mermaid-container w-full" />
    </div>
  );
};

export default DiagramViewer;
