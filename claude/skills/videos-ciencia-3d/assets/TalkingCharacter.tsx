// Personagem falante estilo "foto real + olhos de desenho + boca mexendo".
// Uso: <TalkingCharacter src={staticFile('chars/caracol.png')} width={700}
//        eyes={[{x:.78,y:.18,r:.07},{x:.62,y:.10,r:.07}]}
//        mouth={{x:.55,y:.62,w:.16,h:.14,rotate:0}}
//        audio={staticFile('narracao.mp3')} />
// x/y/r/w/h são frações (0-1) da LARGURA da imagem; (x,y) = centro do elemento.
// Requer: remotion, @remotion/media-utils.
import React from 'react';
import {Img, useCurrentFrame, useVideoConfig, random} from 'remotion';
import {useAudioData, visualizeAudio} from '@remotion/media-utils';

type Eye = {x: number; y: number; r: number; look?: [number, number]};
type Mouth = {x: number; y: number; w: number; h: number; rotate?: number};

export const TalkingCharacter: React.FC<{
  src: string; // PNG com fundo transparente (recorte de foto real)
  width: number; // largura em px na tela
  eyes: Eye[];
  mouth: Mouth;
  audio?: string; // narração; a boca abre conforme o volume
  speaking?: boolean; // force true/false se não houver áudio
  seed?: number;
  style?: React.CSSProperties;
}> = ({src, width, eyes, mouth, audio, speaking = true, seed = 1, style}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const audioData = useAudioData(audio ?? '');

  // --- abertura da boca (0..1) a partir do volume da narração ---
  let open = 0;
  if (audio && audioData) {
    const bars = visualizeAudio({fps, frame, audioData, numberOfSamples: 16});
    const energy = bars.slice(0, 8).reduce((a, b) => a + b, 0) / 8; // graves/médios = voz
    open = Math.min(1, Math.pow(energy * 9, 0.7));
  } else if (speaking) {
    open = 0.5 + 0.5 * Math.sin(frame * 1.7 + seed); // fallback: tagarelar
  }
  open = Math.round(open * 4) / 4; // 5 níveis: boca "de desenho", sem tremedeira

  // --- piscar a cada ~3 s, por 4 frames ---
  const period = Math.round(fps * 3 + random(`blink-${seed}`) * fps);
  const blink = frame % period < 4 ? 0.12 : 1;

  // --- olhar: deriva suave, ou olha onde `look` mandar ---
  const t = frame / fps;
  const wander: [number, number] = [Math.sin(t * 1.3 + seed) * 0.35, Math.cos(t * 0.9 + seed) * 0.25];

  const bob = Math.sin(t * 2.2 + seed) * 4; // respiração
  const px = (f: number) => f * width;

  return (
    <div style={{position: 'relative', width, transform: `translateY(${bob}px)`, ...style}}>
      <Img src={src} style={{width, display: 'block'}} />

      {/* BOCA: elipse escura + língua; altura segue o volume */}
      <div
        style={{
          position: 'absolute',
          left: px(mouth.x - mouth.w / 2),
          top: px(mouth.y - mouth.h / 2),
          width: px(mouth.w),
          height: px(mouth.h),
          transform: `rotate(${mouth.rotate ?? 0}deg)`,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <div
          style={{
            width: '100%',
            height: `${10 + open * 90}%`,
            background: '#2a0d12',
            border: `${Math.max(2, px(0.006))}px solid #130508`,
            borderRadius: '50% 50% 55% 55% / 35% 35% 65% 65%',
            overflow: 'hidden',
            position: 'relative',
            boxShadow: 'inset 0 -6px 0 rgba(0,0,0,.25)',
          }}
        >
          {open > 0.4 && (
            <>
              {/* dentes de cima */}
              <div style={{position: 'absolute', top: 0, left: '18%', right: '18%', height: '28%', background: '#f4efe1', borderRadius: '0 0 40% 40%'}} />
              {/* língua */}
              <div style={{position: 'absolute', bottom: -4, left: '22%', right: '22%', height: '48%', background: '#d9506a', borderRadius: '50% 50% 0 0'}} />
            </>
          )}
        </div>
      </div>

      {/* OLHOS: esclera branca, pupila que olha, brilho, pálpebra no piscar */}
      {eyes.map((e, i) => {
        const d = px(e.r * 2);
        const look = e.look ?? wander;
        const pr = d * 0.24; // raio da pupila
        const maxMove = d / 2 - pr - d * 0.04;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: px(e.x) - d / 2,
              top: px(e.y) - d / 2,
              width: d,
              height: d,
              borderRadius: '50%',
              background: '#fff',
              border: `${Math.max(2, d * 0.07)}px solid #111`,
              boxSizing: 'border-box',
              overflow: 'hidden',
              transform: `scaleY(${blink})`,
              boxShadow: '0 2px 4px rgba(0,0,0,.35)',
            }}
          >
            <div
              style={{
                position: 'absolute',
                width: pr * 2,
                height: pr * 2,
                borderRadius: '50%',
                background: '#0b0b0b',
                left: d / 2 - pr + look[0] * maxMove,
                top: d / 2 - pr + look[1] * maxMove,
              }}
            >
              <div style={{position: 'absolute', width: '30%', height: '30%', borderRadius: '50%', background: '#fff', left: '55%', top: '15%'}} />
            </div>
          </div>
        );
      })}
    </div>
  );
};
