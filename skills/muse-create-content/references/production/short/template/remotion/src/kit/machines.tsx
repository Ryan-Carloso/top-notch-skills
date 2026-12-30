import React from 'react';
import {AbsoluteFill, Easing, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT} from './fonts';
import {COLORS, ContentSweep, SourceText} from './primitives';
import type {Block} from './types';

const CLAMP = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const easeOut = Easing.out(Easing.cubic);

const rise = (frame: number, start = 0, dur = 12) =>
  interpolate(frame, [start - 2, start + dur], [0, 1], {...CLAMP, easing: easeOut});

const Card: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <div
    style={{
      position: 'relative',
      overflow: 'hidden',
      background: COLORS.card,
      border: `1px solid ${COLORS.border}`,
      borderRadius: 24,
      padding: '24px 28px',
      boxSizing: 'border-box',
      ...style,
    }}
  >
    {children}
  </div>
);

export const HookMachine: React.FC<{block: Block}> = ({block}) => {
  const frame = useCurrentFrame();
  const data = block.data;
  const lines = data.lines?.length ? data.lines : [data.headline ?? 'O gancho'];
  const accent = data.accentLine ?? -1;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: 64, right: 64, top: 190, height: 900, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 20}}>
        {lines.map((line, i) => {
          const p = rise(frame, i * 4, 10);
          const size = line.length > 24 ? 66 : line.length > 15 ? 80 : 92;
          const isAccent = i === accent;
          return (
            <div
              key={i}
              style={{
                position: 'relative',
                opacity: Math.max(0.25, p),
                transform: `translateY(${(1 - p) * 34}px)`,
                fontFamily: FONT,
                fontWeight: 700,
                fontSize: size,
                lineHeight: 1.06,
                letterSpacing: -1.5,
                color: COLORS.ink,
              }}
            >
              {isAccent && (
                <div
                  style={{
                    position: 'absolute',
                    left: -8,
                    right: -8,
                    bottom: 4,
                    height: 24,
                    background: COLORS.accent,
                    transformOrigin: 'left center',
                    transform: `scaleX(${interpolate(frame, [4, 24], [0, 1], {...CLAMP, easing: easeOut})})`,
                    opacity: 0.9,
                  }}
                />
              )}
              <span style={{position: 'relative'}}>{line}</span>
            </div>
          );
        })}
      </div>
      <div
        style={{
          position: 'absolute',
          left: 64,
          top: 154,
          width: 120,
          height: 10,
          background: COLORS.accent,
          borderRadius: 5,
          transformOrigin: 'left center',
          transform: `scaleX(${interpolate(frame, [0, 16], [0, 1], {...CLAMP, easing: easeOut})})`,
        }}
      />
      <ContentSweep left={40} top={230} width={1000} height={720} period={64} band={210} />
    </AbsoluteFill>
  );
};

export const MechanismMachine: React.FC<{block: Block}> = ({block}) => {
  const frame = useCurrentFrame();
  const data = block.data;
  const rows = data.rows ?? [];
  const bridgeAt = Math.round(block.dur * 0.56);
  return (
    <AbsoluteFill>
      {data.kicker ? (
        <div style={{position: 'absolute', left: 64, top: 160, fontFamily: FONT, fontWeight: 700, fontSize: 30, letterSpacing: 4, textTransform: 'uppercase', color: COLORS.accent, opacity: rise(frame, 0, 10)}}>
          {data.kicker}
        </div>
      ) : null}
      {data.headline ? (
        <div style={{position: 'absolute', left: 64, right: 64, top: 210, fontFamily: FONT, fontWeight: 700, fontSize: data.headline.length > 44 ? 50 : 60, lineHeight: 1.08, color: COLORS.ink, opacity: rise(frame, 2, 10)}}>
          {data.headline}
        </div>
      ) : null}
      <div style={{position: 'absolute', left: 56, right: 56, top: data.headline ? 360 : 300, display: 'flex', flexDirection: 'column', gap: 20}}>
        {rows.map((row, i) => {
          const start = 8 + i * 7;
          const p = rise(frame, start, 12);
          const grow = interpolate(frame, [start + 4, start + 34], [0, 1], {...CLAMP, easing: easeOut});
          const pct = Math.max(0, Math.min(100, row.pct ?? (i === 0 ? 92 : 55)));
          return (
            <Card key={i} style={{opacity: Math.max(0.2, p), transform: `translateY(${(1 - p) * 24}px)`}}>
              <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', gap: 18}}>
                <div style={{fontFamily: FONT, fontWeight: 700, fontSize: 32, color: COLORS.dim}}>{row.label}</div>
                <div style={{fontFamily: FONT, fontWeight: 700, fontSize: 54, color: row.emphasis ? COLORS.accent2 : COLORS.accent, whiteSpace: 'nowrap'}}>{row.value}</div>
              </div>
              <div style={{marginTop: 16, height: 18, borderRadius: 9, background: 'rgba(148,163,184,0.18)', overflow: 'hidden'}}>
                <div style={{height: '100%', width: `${pct * grow}%`, borderRadius: 9, background: `linear-gradient(90deg, ${COLORS.accent}, ${COLORS.accent2})`}} />
              </div>
              <ContentSweep left={0} top={0} width={940} height={170} period={70} phase={i * 17} band={180} />
            </Card>
          );
        })}
      </div>
      {data.bridge ? (
        <BridgeTag text={data.bridge} start={bridgeAt} />
      ) : null}
      <SourceText data={data} localFrame={frame} />
    </AbsoluteFill>
  );
};

const BridgeTag: React.FC<{text: string; start: number; top?: number}> = ({text, start, top = 900}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (frame < start) {
    return null;
  }
  const s = spring({frame: frame - start, fps, config: {damping: 14, stiffness: 170}});
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top, display: 'flex', justifyContent: 'center', transform: `scale(${0.8 + 0.2 * s})`, opacity: Math.min(1, s * 1.4)}}>
      <div style={{position: 'relative', overflow: 'hidden', padding: '20px 28px', borderRadius: 18, border: `2px solid ${COLORS.accent}`, background: 'rgba(255,122,26,0.14)', fontFamily: FONT, fontWeight: 700, fontSize: 34, lineHeight: 1.15, textAlign: 'center', color: COLORS.ink}}>
        {text}
        <ContentSweep left={0} top={0} width={900} height={120} period={54} band={150} />
      </div>
    </div>
  );
};

export const TwistMachine: React.FC<{block: Block}> = ({block}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const data = block.data;
  const items = data.items?.length ? data.items : (data.rows ?? []);
  const n = Math.max(1, items.length);
  const step = Math.max(6, Math.round((block.dur * 0.36) / n));
  const punchAt = Math.round(block.dur * 0.54);
  const compact = items.length > 3;
  return (
    <AbsoluteFill>
      {data.kicker ? (
        <div style={{position: 'absolute', left: 64, top: 148, fontFamily: FONT, fontWeight: 700, fontSize: 30, letterSpacing: 4, textTransform: 'uppercase', color: COLORS.accent, opacity: rise(frame, 0, 10)}}>
          {data.kicker}
        </div>
      ) : null}
      {data.headline ? (
        <div style={{position: 'absolute', left: 64, right: 64, top: 194, fontFamily: FONT, fontWeight: 700, fontSize: 46, lineHeight: 1.08, color: COLORS.ink, opacity: rise(frame, 1, 10)}}>
          {data.headline}
        </div>
      ) : null}
      <div style={{position: 'absolute', left: 56, right: 56, top: data.headline ? 290 : 230, display: 'flex', flexDirection: 'column', gap: compact ? 12 : 16}}>
        {items.map((row, i) => {
          const p = rise(frame, 4 + i * step, 10);
          return (
            <Card key={i} style={{padding: compact ? '16px 22px' : '20px 24px', borderLeft: `8px solid ${row.emphasis ? COLORS.accent2 : COLORS.accent}`, opacity: Math.max(0.18, p), transform: `translateY(${(1 - p) * 20}px)`}}>
              <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 16}}>
                <div style={{fontFamily: FONT, fontWeight: 700, fontSize: compact ? 30 : 34, lineHeight: 1.14, color: COLORS.ink}}>{row.label}</div>
                {row.value ? <div style={{fontFamily: FONT, fontWeight: 700, fontSize: compact ? 34 : 40, color: COLORS.accent2, whiteSpace: 'nowrap'}}>{row.value}</div> : null}
              </div>
            </Card>
          );
        })}
      </div>
      <ContentSweep left={48} top={220} width={984} height={640} period={68} band={190} />
      {data.punchline ? (
        <div style={{position: 'absolute', left: 56, right: 56, top: 880, opacity: frame >= punchAt ? 1 : 0, transform: `scale(${frame >= punchAt ? 0.86 + 0.14 * spring({frame: frame - punchAt, fps, config: {damping: 12, stiffness: 190}}) : 0.86})`}}>
          <div style={{position: 'relative', overflow: 'hidden', borderRadius: 24, padding: '26px 28px', background: `linear-gradient(135deg, ${COLORS.accent}, #ffb347)`, color: '#140b02', fontFamily: FONT, fontWeight: 700, fontSize: data.punchline.length > 34 ? 42 : 52, lineHeight: 1.08, textAlign: 'center'}}>
            {data.punchline}
            <ContentSweep left={0} top={0} width={960} height={180} period={50} band={160} />
          </div>
        </div>
      ) : null}
      <SourceText data={data} localFrame={frame} />
    </AbsoluteFill>
  );
};

export const RuleMachine: React.FC<{block: Block}> = ({block}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const data = block.data;
  const cards = (data.cards ?? []).slice(0, 3);
  const chipAt = Math.round(block.dur * 0.5);
  return (
    <AbsoluteFill>
      {data.kicker ? (
        <div style={{position: 'absolute', left: 64, top: 148, fontFamily: FONT, fontWeight: 700, fontSize: 30, letterSpacing: 4, textTransform: 'uppercase', color: COLORS.accent, opacity: rise(frame, 0, 10)}}>
          {data.kicker}
        </div>
      ) : null}
      {data.headline ? (
        <div style={{position: 'absolute', left: 64, right: 64, top: 194, fontFamily: FONT, fontWeight: 700, fontSize: 50, lineHeight: 1.08, color: COLORS.ink, opacity: rise(frame, 1, 10)}}>
          {data.headline}
        </div>
      ) : null}
      <div style={{position: 'absolute', left: 56, right: 56, top: data.headline ? 300 : 220, display: 'flex', flexDirection: 'column', gap: 18}}>
        {cards.map((card, i) => {
          const start = 4 + i * 10;
          const p = rise(frame, start, 10);
          return (
            <Card key={i} style={{display: 'flex', alignItems: 'center', gap: 22, padding: '22px 26px', opacity: Math.max(0.18, p), transform: `translateY(${(1 - p) * 24}px)`}}>
              <div style={{flex: '0 0 auto', width: 68, height: 68, borderRadius: 34, display: 'flex', alignItems: 'center', justifyContent: 'center', background: 'rgba(255,122,26,0.18)', border: `2px solid ${COLORS.accent}`, fontFamily: FONT, fontWeight: 700, fontSize: 34, color: COLORS.accent}}>
                {card.icon ?? i + 1}
              </div>
              <div style={{minWidth: 0}}>
                <div style={{fontFamily: FONT, fontWeight: 700, fontSize: 38, lineHeight: 1.1, color: COLORS.ink}}>{card.title}</div>
                {card.text ? <div style={{marginTop: 6, fontFamily: FONT, fontSize: 28, lineHeight: 1.2, color: COLORS.dim}}>{card.text}</div> : null}
              </div>
              <ContentSweep left={0} top={0} width={940} height={160} period={64} phase={i * 13} band={170} />
            </Card>
          );
        })}
      </div>
      {data.chip ? (
        <div style={{position: 'absolute', left: 60, right: 60, top: 880, display: 'flex', justifyContent: 'center', opacity: frame >= chipAt ? 1 : 0, transform: `scale(${frame >= chipAt ? 0.88 + 0.12 * spring({frame: frame - chipAt, fps, config: {damping: 13, stiffness: 190}}) : 0.88})`}}>
          <div style={{position: 'relative', overflow: 'hidden', padding: '18px 30px', borderRadius: 999, background: COLORS.accent, color: '#140b02', fontFamily: FONT, fontWeight: 700, fontSize: 36}}>
            {data.chip}
            <ContentSweep left={0} top={0} width={700} height={90} period={48} band={140} />
          </div>
        </div>
      ) : null}
      <SourceText data={data} localFrame={frame} />
    </AbsoluteFill>
  );
};

export const CtaMachine: React.FC<{block: Block}> = ({block}) => {
  const frame = useCurrentFrame();
  const data = block.data;
  const pulse = 1 + Math.sin(frame / 8) * 0.025;
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', padding: '0 70px', textAlign: 'center'}}>
      <div style={{fontFamily: FONT, fontWeight: 700, fontSize: (data.headline ?? '').length > 28 ? 62 : 78, lineHeight: 1.08, color: COLORS.ink, transform: `translateY(${interpolate(frame, [0, 14], [26, 0], {...CLAMP, easing: easeOut})}px)`}}>
        {data.headline ?? 'Siga para mais histórias'}
      </div>
      {data.sub ? (
        <div style={{marginTop: 24, fontFamily: FONT, fontSize: 38, lineHeight: 1.25, color: COLORS.dim}}>{data.sub}</div>
      ) : null}
      {data.button ? (
        <div style={{marginTop: 46, padding: '24px 44px', borderRadius: 999, background: COLORS.accent, color: '#140b02', fontFamily: FONT, fontWeight: 700, fontSize: 40, transform: `scale(${pulse})`}}>
          {data.button}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

export const MachineView: React.FC<{block: Block}> = ({block}) => {
  switch (block.machine) {
    case 'hook':
    case 'ledger':
    case 'choicehook':
    case 'muse':
      return <HookMachine block={block} />;
    case 'mechanism':
    case 'price':
    case 'split':
      return <MechanismMachine block={block} />;
    case 'twist':
    case 'trend':
      return <TwistMachine block={block} />;
    case 'rule':
      return <RuleMachine block={block} />;
    case 'cta':
      return <CtaMachine block={block} />;
    default:
      return <HookMachine block={block} />;
  }
};
