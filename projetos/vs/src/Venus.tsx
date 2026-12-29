import React, {useMemo} from 'react';
import {Audio, AbsoluteFill, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useLoader, useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {loadFont} from '@remotion/google-fonts/Montserrat';
import {CAPTIONS, FPS, SCENES, TOTAL_SEC} from './timing';

const {fontFamily} = loadFont('normal', {weights: ['800']});
const S = SCENES;
const sec = (f: number) => f / FPS;
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const tex = (n: string) => staticFile(`tex/${n}.jpg`);

const glowTexture = () => {
  const c = document.createElement('canvas');
  c.width = c.height = 256;
  const g = c.getContext('2d')!;
  const gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  gr.addColorStop(0, 'rgba(255,240,180,1)');
  gr.addColorStop(0.25, 'rgba(255,190,70,0.55)');
  gr.addColorStop(1, 'rgba(255,120,20,0)');
  g.fillStyle = gr;
  g.fillRect(0, 0, 256, 256);
  return new THREE.CanvasTexture(c);
};

const Stars: React.FC<{color?: string}> = ({color = '#ffffff'}) => {
  const geo = useMemo(() => {
    const n = 500;
    const p = new Float32Array(n * 3);
    let seed = 7;
    const r = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    for (let i = 0; i < n; i++) {
      p[i * 3] = (r() - 0.5) * 40;
      p[i * 3 + 1] = (r() - 0.5) * 60;
      p[i * 3 + 2] = -12 - r() * 8;
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    return g;
  }, []);
  return (
    <points geometry={geo}>
      <pointsMaterial color={color} size={0.07} sizeAttenuation />
    </points>
  );
};

// Planeta com contorno cel-shading (malha invertida preta +2%)
const Planet: React.FC<{
  map: THREE.Texture; r: number; pos: [number, number, number]; spin: number; outline?: boolean; emissive?: boolean;
  children?: React.ReactNode;
}> = ({map, r, pos, spin, outline = true, emissive = false, children}) => (
  <group position={pos}>
    <group rotation={[0.05, spin, 0]}>
      <mesh>
        <sphereGeometry args={[r, 48, 48]} />
        {emissive ? <meshBasicMaterial map={map} /> : <meshLambertMaterial map={map} />}
      </mesh>
      {children}
    </group>
    {outline && (
      <mesh scale={1.025}>
        <sphereGeometry args={[r, 32, 32]} />
        <meshBasicMaterial color="#000" side={THREE.BackSide} />
      </mesh>
    )}
  </group>
);

const Sun: React.FC<{pos: [number, number, number]; r: number; map: THREE.Texture; glow: THREE.Texture; t: number}> = ({pos, r, map, glow, t}) => (
  <group position={pos}>
    <mesh rotation={[0, t * 0.3, 0]}>
      <sphereGeometry args={[r, 32, 32]} />
      <meshBasicMaterial map={map} color="#ffd070" />
    </mesh>
    <sprite scale={[r * 6, r * 6, 1]}>
      <spriteMaterial map={glow} blending={THREE.AdditiveBlending} depthWrite={false} transparent opacity={0.9} />
    </sprite>
  </group>
);

const Arrow: React.FC<{pos: [number, number, number]; dir: 1 | -1; color: string; len?: number}> = ({pos, dir, color, len = 1.1}) => (
  <group position={pos} scale={[dir, 1, 1]}>
    <mesh rotation={[0, 0, -Math.PI / 2]} position={[-len / 2 + 0.1, 0, 0]}>
      <cylinderGeometry args={[0.05, 0.05, len, 12]} />
      <meshBasicMaterial color={color} />
    </mesh>
    <mesh rotation={[0, 0, -Math.PI / 2]} position={[0.28, 0, 0]}>
      <coneGeometry args={[0.2, 0.4, 16]} />
      <meshBasicMaterial color={color} />
    </mesh>
  </group>
);

const World: React.FC<{frame: number}> = ({frame}) => {
  const t = sec(frame);
  const {camera, scene} = useThree();
  const [venusMap, venusAtm, earthMap, sunMap, ] = useLoader(THREE.TextureLoader, [
    tex('2k_venus_atmosphere'), tex('2k_venus_surface'), tex('2k_earth_daymap'), tex('2k_sun'),
  ]);
  const glow = useMemo(glowTexture, []);
  const cloud = venusMap; // atmosfera = aparência real de Vênus
  const surface = venusAtm;

  const inTwist = t >= S.twist && t < S.loop;
  scene.background = null;

  // shake de 6 frames na virada
  const tf = frame - Math.round(S.twist * FPS);
  const shake = inTwist && tf >= 0 && tf < 6 ? (6 - tf) * 0.05 : 0;
  const sx = shake * Math.sin(frame * 12), sy = shake * Math.cos(frame * 9);

  const lights = (
    <>
      <ambientLight intensity={1.35} />
      <directionalLight position={[-4, 3, 5]} intensity={2.2} color="#fff0d0" />
    </>
  );

  let camPos: [number, number, number] = [0, 0, 10];
  let look: [number, number, number] = [0, 0, 0];
  let content: React.ReactNode = null;

  if (t < S.compare || t >= S.loop) {
    // Gancho e fecho em loop: mesma câmera e Sol nascendo a oeste (esquerda)
    const isLoop = t >= S.loop;
    const lt = isLoop ? (t - S.loop) / (TOTAL_SEC - S.loop) : t / S.compare;
    const sunY = isLoop ? interpolate(lt, [0, 1], [-1.8, -0.8], clamp) : interpolate(lt, [0, 1], [-0.8, 0.6], clamp);
    const x = isLoop ? interpolate(lt, [0, 1], [0.35, 0], clamp) : interpolate(lt, [0, 1], [0, -0.35], clamp);
    camPos = [x, -0.4, 10];
    look = [0, 0, 0];
    content = (
      <>
        <Sun pos={[-2.5, sunY, -6]} r={0.9} map={sunMap} glow={glow} t={t} />
        <Planet map={cloud} r={1.25} pos={[0.3, 1.0, 0]} spin={-t * 0.45} />
        <Arrow pos={[0.3, 1.0, 1.6]} dir={-1} color="#ffcf3a" />
      </>
    );
  } else if (t < S.day) {
    const lt = (t - S.compare) / (S.day - S.compare);
    camPos = [interpolate(lt, [0, 1], [-0.4, 0.4]), 0.4, 10];
    content = (
      <>
        <Planet map={earthMap} r={0.95} pos={[0, 2.1, 0]} spin={t * 1.2} />
        <Arrow pos={[0, 2.1, 1.3]} dir={1} color="#4bd4ff" len={0.9} />
        <Planet map={cloud} r={0.95} pos={[0, 0.0, 0]} spin={-t * 1.2} />
        <Arrow pos={[0, 0.0, 1.3]} dir={-1} color="#ffcf3a" len={0.9} />
      </>
    );
  } else if (t < S.impact) {
    const lt = (t - S.day) / (S.impact - S.day);
    const orbit = lt * Math.PI * 2;
    const R = 1.6;
    const pos: [number, number, number] = [Math.cos(orbit) * R, 0, Math.sin(orbit) * R];
    camPos = [0, 4.8, 9.5];
    look = [0, -1.3, 0];
    content = (
      <>
        <Sun pos={[0, 0, 0]} r={0.55} map={sunMap} glow={glow} t={t} />
        <Planet map={cloud} r={0.42} pos={pos} spin={-lt * Math.PI * 2 * 0.926}>
          <mesh position={[0.43, 0, 0]}>
            <sphereGeometry args={[0.08, 12, 12]} />
            <meshBasicMaterial color="#ff2a4d" />
          </mesh>
        </Planet>
        <mesh rotation={[Math.PI / 2, 0, 0]}>
          <ringGeometry args={[R - 0.015, R + 0.015, 128]} />
          <meshBasicMaterial color="#ffffff" transparent opacity={0.35} side={THREE.DoubleSide} />
        </mesh>
      </>
    );
  } else if (t < S.atmo) {
    // impacto
    const hitT = S.impact + 2.2;
    const p = interpolate(t, [S.impact + 0.8, hitT], [0, 1], {...clamp, easing: Easing.in(Easing.quad)});
    const ip: [number, number, number] = [
      interpolate(p, [0, 1], [-3.6, -0.95]), interpolate(p, [0, 1], [4.4, 1.5]), interpolate(p, [0, 1], [1, 1.0]),
    ];
    const after = t >= hitT;
    const dt = Math.max(0, t - hitT);
    const spin = after
      ? 1.5 * (t - S.impact) - 2.3 * (1 - Math.exp(-dt * 2.5)) * 0 - 4 * (1 - Math.exp(-dt * 1.6)) - 0.0
      : 1.5 * (t - S.impact);
    const hs = after && dt < 0.25 ? (0.25 - dt) * 1.2 : 0;
    camPos = [hs * Math.sin(frame * 11), hs * Math.cos(frame * 13), 10];
    content = (
      <>
        <Planet map={cloud} r={1.25} pos={[0.3, 1.0, 0]} spin={spin} />
        {!after && (
          <group position={ip}>
            <mesh rotation={[t * 3, t * 2, 0]}>
              <icosahedronGeometry args={[0.5, 1]} />
              <meshLambertMaterial color="#8a7f78" />
            </mesh>
            <mesh rotation={[t * 3, t * 2, 0]} scale={1.06}>
              <icosahedronGeometry args={[0.55, 1]} />
              <meshBasicMaterial color="#000" side={THREE.BackSide} />
            </mesh>
          </group>
        )}
        {after && dt < 0.6 && (
          <sprite position={[-0.85, 1.4, 1.2]} scale={[dt * 14 + 1, dt * 14 + 1, 1]}>
            <spriteMaterial map={glow} blending={THREE.AdditiveBlending} transparent opacity={1 - dt / 0.6} depthWrite={false} />
          </sprite>
        )}
        {after && <Debris dt={dt} />}
      </>
    );
  } else if (t < S.twist) {
    const lt = (t - S.atmo) / (S.twist - S.atmo);
    camPos = [0, 0, 10 - lt * 0.8];
    content = (
      <>
        <Planet map={surface} r={1.05} pos={[0, 1.0, 0]} spin={-t * 0.3} outline={false}>
          <mesh rotation={[0, t * 0.7, 0]}>
            <sphereGeometry args={[1.05 * 1.14, 48, 48]} />
            <meshLambertMaterial map={cloud} transparent opacity={0.8} />
          </mesh>
        </Planet>
        <mesh position={[0, 1.0, 0]} scale={1.14 * 1.025}>
          <sphereGeometry args={[1.05, 32, 32]} />
          <meshBasicMaterial color="#000" side={THREE.BackSide} />
        </mesh>
        <Arrow pos={[0, 2.65, 0.5]} dir={1} color="#4bd4ff" len={1.2} />
        <Arrow pos={[0, 1.0, 1.5]} dir={-1} color="#ffcf3a" len={0.8} />
      </>
    );
  } else {
    // virada: cenário chapado azul-noite, Vênus enorme
    const lt = (t - S.twist) / (S.loop - S.twist);
    camPos = [sx, sy, 10 - lt * 1.2];
    content = (
      <Planet map={cloud} r={1.45} pos={[0, 1.0, 0]} spin={-t * 1.4} />
    );
  }

  camera.position.set(...camPos);
  camera.lookAt(...look);
  (camera as THREE.PerspectiveCamera).fov = 38;
  camera.updateProjectionMatrix();

  return (
    <>
      {lights}
      {!inTwist && <Stars />}
      {content}
    </>
  );
};

const Debris: React.FC<{dt: number}> = ({dt}) => {
  const items = useMemo(() => Array.from({length: 22}, (_, i) => {
    const a = (i / 22) * Math.PI * 2 + i;
    return {a, v: 1.5 + (i % 5) * 0.7, z: ((i * 37) % 10) / 10};
  }), []);
  return (
    <group position={[-0.85, 1.4, 1.1]}>
      {items.map((d, i) => (
        <mesh key={i} position={[Math.cos(d.a) * d.v * dt, Math.sin(d.a) * d.v * dt, d.z]} scale={Math.max(0, 1 - dt / 1.6)}>
          <icosahedronGeometry args={[0.08, 0]} />
          <meshBasicMaterial color={i % 2 ? '#ffb03a' : '#8a7f78'} />
        </mesh>
      ))}
    </group>
  );
};

const SpeedLines: React.FC<{frame: number}> = ({frame}) => {
  const lines = useMemo(() => Array.from({length: 38}, (_, i) => ({a: (i / 38) * 360 + (i % 3) * 3, l: 0.5 + ((i * 53) % 10) / 20})), []);
  return (
    <svg width="1080" height="1920" style={{position: 'absolute', inset: 0}}>
      {lines.map((ln, i) => {
        const ph = ((frame * 0.06 + i * 0.137) % 1);
        const r1 = 380 + ph * 1100, r2 = r1 + 160 * ln.l + 60;
        const rad = (ln.a * Math.PI) / 180;
        return <line key={i} x1={540 + Math.cos(rad) * r1} y1={1000 + Math.sin(rad) * r1} x2={540 + Math.cos(rad) * r2} y2={1000 + Math.sin(rad) * r2}
          stroke="#fff" strokeOpacity={0.8} strokeWidth={9} strokeLinecap="round" />;
      })}
    </svg>
  );
};

const Caption: React.FC<{frame: number}> = ({frame}) => {
  const t = sec(frame);
  const c = CAPTIONS.find((x) => t >= x.s && t < x.e);
  if (!c) return null;
  const f = frame - Math.round(c.s * FPS);
  const sc = interpolate(f, [0, 3], [1.07, 1], clamp);
  return (
    <div style={{position: 'absolute', top: 1382, left: 70, right: 70, transform: `translateY(-50%) scale(${sc})`, textAlign: 'center',
      fontFamily, fontWeight: 800, fontSize: 92, lineHeight: 1.1, color: '#fff', letterSpacing: 1,
      WebkitTextStroke: '14px #000', paintOrder: 'stroke fill', textShadow: '0 8px 0 rgba(0,0,0,.55)'}}>
      {c.t}
    </div>
  );
};

export const Venus: React.FC = () => {
  const frame = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const t = sec(frame);
  const twist = t >= S.twist && t < S.loop;
  return (
    <AbsoluteFill style={{background: twist ? '#1a1fd6' : '#04060f'}}>
      {twist && (
        <>
          <div style={{position: 'absolute', left: -200, top: 150, width: 700, height: 700, borderRadius: '50%', background: 'rgba(255,60,200,.7)', filter: 'blur(120px)'}} />
          <div style={{position: 'absolute', right: -250, top: 900, width: 800, height: 800, borderRadius: '50%', background: 'rgba(80,220,255,.6)', filter: 'blur(140px)'}} />
          <SpeedLines frame={frame} />
        </>
      )}
      <ThreeCanvas width={width} height={height} camera={{fov: 38, position: [0, 0, 10]}}>
        <World frame={frame} />
      </ThreeCanvas>
      <Audio src={staticFile('narr.mp3')} />
      <Caption frame={frame} />
    </AbsoluteFill>
  );
};
