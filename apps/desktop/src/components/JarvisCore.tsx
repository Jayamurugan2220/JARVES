import React, { useRef, useMemo } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Sphere, Points, PointMaterial } from '@react-three/drei';
import * as THREE from 'three';

// Particle Sphere Component
const ParticleCore = () => {
  const pointsRef = useRef<THREE.Points>(null);

  const particlesCount = 1000;
  const positions = useMemo(() => {
    const positions = new Float32Array(particlesCount * 3);
    for (let i = 0; i < particlesCount; i++) {
        // Random point on sphere
        const u = Math.random();
        const v = Math.random();
        const theta = 2 * Math.PI * u;
        const phi = Math.acos(2 * v - 1);
        const radius = 2.2;
        
        positions[i * 3] = radius * Math.sin(phi) * Math.cos(theta); // x
        positions[i * 3 + 1] = radius * Math.sin(phi) * Math.sin(theta); // y
        positions[i * 3 + 2] = radius * Math.cos(phi); // z
    }
    return positions;
  }, [particlesCount]);

  useFrame((state) => {
    if (pointsRef.current) {
        pointsRef.current.rotation.y = state.clock.elapsedTime * 0.2;
        pointsRef.current.rotation.z = Math.sin(state.clock.elapsedTime * 0.1) * 0.1;
    }
  });

  return (
    <Points ref={pointsRef} positions={positions}>
      <PointMaterial transparent color="#00d2ff" size={0.03} sizeAttenuation depthWrite={false} blending={THREE.AdditiveBlending} />
    </Points>
  );
};

const AnimatedRings = () => {
    const ring1Ref = useRef<THREE.Mesh>(null);
    const ring2Ref = useRef<THREE.Mesh>(null);
    const ring3Ref = useRef<THREE.Mesh>(null);

    useFrame((state) => {
        const time = state.clock.elapsedTime;
        if (ring1Ref.current) ring1Ref.current.rotation.x = time * 0.5;
        if (ring1Ref.current) ring1Ref.current.rotation.y = time * 0.3;

        if (ring2Ref.current) ring2Ref.current.rotation.x = time * -0.4;
        if (ring2Ref.current) ring2Ref.current.rotation.y = time * -0.6;

        if (ring3Ref.current) ring3Ref.current.rotation.z = time * 0.2;
    });

    return (
        <group>
            {/* Inner Ring */}
            <mesh ref={ring1Ref}>
                <torusGeometry args={[1.5, 0.02, 16, 100]} />
                <meshBasicMaterial color="#00d2ff" wireframe transparent opacity={0.6} blending={THREE.AdditiveBlending} />
            </mesh>
            
            {/* Middle Ring */}
            <mesh ref={ring2Ref}>
                <torusGeometry args={[2.5, 0.04, 16, 100]} />
                <meshBasicMaterial color="#ffcf33" transparent opacity={0.3} blending={THREE.AdditiveBlending} />
            </mesh>

            {/* Outer Ring with dash */}
            <mesh ref={ring3Ref} rotation={[Math.PI / 2, 0, 0]}>
                <torusGeometry args={[3.2, 0.01, 16, 100]} />
                <meshBasicMaterial color="#00d2ff" transparent opacity={0.2} />
            </mesh>
        </group>
    );
};

const CenterOrb = () => {
    const ref = useRef<THREE.Mesh>(null);

    useFrame((state) => {
        if(ref.current) {
            const scale = 1 + Math.sin(state.clock.elapsedTime * 2) * 0.1;
            ref.current.scale.set(scale, scale, scale);
        }
    });

    return (
        <Sphere ref={ref} args={[0.5, 32, 32]}>
            <meshBasicMaterial color="#00ffff" transparent opacity={0.8} />
        </Sphere>
    );
};


const JarvisCore: React.FC = () => {
  return (
    <div className="relative flex h-full w-full items-center justify-center pointer-events-none">
        
       {/* UI Overlay */}
       <div className="absolute z-10 flex flex-col items-center justify-center">
            <div className="text-xs font-bold text-[#00d2ff] glow-text tracking-[0.2em] animate-pulse">SYSTEM ACTIVE</div>
            <div className="text-[10px] text-[#00d2ff]/60 tracking-widest mt-1">HOLOGRAPHIC PROJECTION</div>
       </div>

       {/* ThreeJS Canvas */}
      <div className="absolute inset-0 pointer-events-auto">
        <Canvas camera={{ position: [0, 0, 7], fov: 60 }}>
            {/* Minimal interaction to not disrupt UI */}
            <OrbitControls enableZoom={false} enablePan={false} autoRotate autoRotateSpeed={0.5} />
            <ambientLight intensity={0.5} />
            <pointLight position={[10, 10, 10]} intensity={2} color="#00d2ff" />
            
            <CenterOrb />
            <AnimatedRings />
            <ParticleCore />
        </Canvas>
      </div>
      
    </div>
  );
};

export default JarvisCore;
