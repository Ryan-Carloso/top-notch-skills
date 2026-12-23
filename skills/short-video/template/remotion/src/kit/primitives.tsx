import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {useAudit} from './AuditContext';
import {FONT} from './fonts';

export const COLORS = {
  bg: '#070b14',
  ink: '#f4f7fb',
  dim: '#a9b4c6',
  accent: '#ff7a1a',
  accent2: '#ffd166',
  card: 'rgba(13,20,34,0.88)',
  border: 'rgba(148,163,184,0.22)',
};

export const Backdrop: React.FC = () => {
  const frame = useCurrentFrame();
  const audit = useAudit();
  const t = audit ? 0 : frame;
  return (
    <AbsoluteFill style={{backgroundColor: COLORS.bg}}>
      <AbsoluteFill
        style={{
          background: `radial-gradient(900px 700px at ${18 + Math.sin(t / 90) * 6}% ${12 + Math.cos(t / 110) * 5}%, rgba(255,122,26,0.20), transparent 62%), radial-gradient(800px 800px at ${85 + Math.cos(t / 100) * 5}% ${78 + Math.sin(t / 120) * 4}%, rgba(56,189,248,0.14), transparent 60%), linear-gradient(180deg, #070b14 0%, #0a1020 55%, #060912 100%)`,
        }}
      />
      {!audit && (
        <AbsoluteFill
          style={{
            backgroundImage:
              'linear-gradient(rgba(148,163,184,0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(148,163,184,0.05) 1px, transparent 1px)',
            backgroundSize: '90px 90px',
            opacity: 0.55,
            transform: `translateY(${(frame * 0.4) % 90}px)`,
          }}
        />
      )}
      <AbsoluteFill
        style={{
          background: 'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.55) 100%)',
        }}
      />
    </AbsoluteFill>
  );
};

export const LightSweep: React.FC = () => {
  const frame = useCurrentFrame();
  const audit = useAudit();
  if (audit) {
    return null;
  }
  const x = ((frame * 9) % 1800) - 400;
  return (
    <AbsoluteFill style={{pointerEvents: 'none', overflow: 'hidden'}}>
      <div
        style={{
          position: 'absolute',
          top: 0,
          bottom: 0,
          left: x,
          width: 320,
          transform: 'skewX(-14deg)',
          background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.055), transparent)',
        }}
      />
    </AbsoluteFill>
  );
};

export const ProgressBar: React.FC<{total: number}> = ({total}) => {
  const frame = useCurrentFrame();
  const audit = useAudit();
  if (audit) {
    return null;
  }
  const pct = Math.min(1, frame / Math.max(1, total - 1));
  return (
    <div style={{position: 'absolute', top: 0, left: 0, right: 0, height: 8, background: 'rgba(148,163,184,0.16)'}}>
      <div style={{height: '100%', width: `${pct * 100}%`, background: `linear-gradient(90deg, ${COLORS.accent}, ${COLORS.accent2})`}} />
    </div>
  );
};

export const ContentSweep: React.FC<{
  left: number;
  top: number;
  width: number;
  height: number;
  period?: number;
  band?: number;
  phase?: number;
  radius?: number;
}> = ({left, top, width, height, period = 78, band = 190, phase = 0, radius = 24}) => {
  const frame = useCurrentFrame();
  const span = width + band * 2;
  const x = (((frame + phase) % period) / period) * span - band;
  return (
    <div
      style={{
        position: 'absolute',
        left,
        top,
        width,
        height,
        overflow: 'hidden',
        borderRadius: radius,
        pointerEvents: 'none',
      }}
    >
      <div
        style={{
          position: 'absolute',
          top: 0,
          bottom: 0,
          left: x,
          width: band,
          background:
            'linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,0.22) 45%, rgba(255,255,255,0.30) 50%, rgba(255,255,255,0.22) 55%, rgba(255,255,255,0))',
        }}
      />
    </div>
  );
};

export const SourceText: React.FC<{
  data: {source?: string; sourceAt?: number; sourceBox?: [number, number, number, number]};
  localFrame: number;
}> = ({data, localFrame}) => {
  if (!data.source) {
    return null;
  }
  const at = data.sourceAt ?? 0;
  if (localFrame < at) {
    return null;
  }
  const [x, y, w, h] = data.sourceBox ?? [60, 1130, 960, 120];
  const opacity = interpolate(localFrame, [at, at + 6], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <div
      style={{
        position: 'absolute',
        left: x,
        top: y,
        width: w,
        height: h,
        fontFamily: FONT,
        fontSize: 32,
        lineHeight: 1.22,
        fontWeight: 400,
        color: '#dbe3f0',
        opacity,
        overflow: 'hidden',
      }}
    >
      {data.source}
    </div>
  );
};

export const Captions: React.FC<{
  blocks: {id: string; voiceStart?: number; captionTimes: [number, number][]; chunks: string[]}[];
}> = ({blocks}) => {
  const frame = useCurrentFrame();
  for (const b of blocks) {
    const vs = b.voiceStart ?? 0;
    for (let i = 0; i < b.chunks.length; i++) {
      const [cs, ce] = b.captionTimes?.[i] ?? [0, 0];
      if (frame >= vs + cs && frame <= vs + ce) {
        return (
          <div
            style={{
              position: 'absolute',
              left: 60,
              right: 60,
              top: 1400,
              height: 320,
              display: 'flex',
              justifyContent: 'center',
              alignItems: 'flex-start',
            }}
          >
            <div
              style={{
                maxWidth: 960,
                textAlign: 'center',
                fontFamily: FONT,
                fontWeight: 700,
                fontSize: 54,
                lineHeight: 1.18,
                color: '#ffffff',
                textShadow: '0 4px 25px rgba(0,0,0,0.9)',
              }}
            >
              {b.chunks[i]}
            </div>
          </div>
        );
      }
    }
  }
  return null;
};
