import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile} from 'remotion';
import {AuditContext} from './AuditContext';
import {ensureFonts, FONT} from './fonts';
import {MachineView} from './machines';
import {Backdrop, Captions, LightSweep, ProgressBar} from './primitives';
import {story as defaultStory} from '../story/story';

export const Story: React.FC<{audit?: boolean}> = ({audit = false}) => {
  ensureFonts();
  const story = defaultStory;
  const total =
    story.durationInFrames ||
    story.blocks.reduce((acc, b) => Math.max(acc, b.start + b.dur), 0);
  return (
    <AbsoluteFill style={{backgroundColor: '#070b14', color: '#f4f7fb', fontFamily: FONT}}>
      <AuditContext.Provider value={audit}>
        <Backdrop />
        <LightSweep />
        {story.blocks.map((b) => {
          const voiceStart = b.voiceStart ?? b.start;
          const lead = Math.max(0, voiceStart - b.start);
          return (
            <Sequence
              key={`voice-${b.id}`}
              from={voiceStart}
              durationInFrames={Math.max(1, b.dur - lead)}
            >
              {b.audio ? <Audio src={staticFile(b.audio)} volume={1} /> : null}
            </Sequence>
          );
        })}
        {story.blocks.map((b) => (
          <Sequence key={b.id} from={b.start} durationInFrames={b.dur}>
            {!audit && b.machine !== 'cta' ? (
              <Audio src={staticFile('story/sfx/whoosh.wav')} volume={0.35} />
            ) : null}
            {b.machine === 'twist' ? (
              <Audio src={staticFile('story/sfx/impact.wav')} volume={0.4} />
            ) : null}
            <MachineView block={b} />
          </Sequence>
        ))}
        <Audio src={staticFile('story/music.wav')} volume={0.085} loop />
        <ProgressBar total={total} />
        {!audit ? <Captions blocks={story.blocks} /> : null}
      </AuditContext.Provider>
    </AbsoluteFill>
  );
};
