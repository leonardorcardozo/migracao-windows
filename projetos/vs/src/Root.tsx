import React from 'react';
import {Composition} from 'remotion';
import {Venus} from './Venus';
import {FPS, TOTAL_SEC} from './timing';
export const Root: React.FC = () => (
  <Composition id="Venus" component={Venus} width={1080} height={1920} fps={FPS}
    durationInFrames={Math.round(TOTAL_SEC * FPS)} />
);
