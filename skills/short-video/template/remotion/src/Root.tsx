import React from 'react';
import {Composition} from 'remotion';
import {Story} from './kit/StoryRenderer';
import {story} from './story/story';

const total =
  story.durationInFrames ||
  story.blocks.reduce((acc, b) => Math.max(acc, b.start + b.dur), 0);

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Story"
      component={Story as unknown as React.FC<Record<string, unknown>>}
      durationInFrames={total}
      fps={story.fps}
      width={story.width}
      height={story.height}
      defaultProps={{audit: false}}
    />
  );
};
