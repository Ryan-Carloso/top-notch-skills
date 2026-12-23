import {continueRender, delayRender, staticFile} from 'remotion';

export const FONT = 'ShortVideoSans, DejaVu Sans, sans-serif';
export const FONT_MONO = 'ShortVideoMono, DejaVu Sans Mono, monospace';

let started = false;
export const ensureFonts = () => {
  if (started || typeof document === 'undefined') {
    return;
  }
  started = true;
  const handle = delayRender('load local fonts');
  Promise.all([
    new FontFace('ShortVideoSans', `url(${staticFile('fonts/DejaVuSans.ttf')})`, {
      weight: '400',
    }).load(),
    new FontFace('ShortVideoSans', `url(${staticFile('fonts/DejaVuSans-Bold.ttf')})`, {
      weight: '700',
    }).load(),
    new FontFace('ShortVideoMono', `url(${staticFile('fonts/DejaVuSansMono.ttf')})`, {
      weight: '400',
    }).load(),
  ])
    .then((faces) => {
      faces.forEach((f) => document.fonts.add(f));
      continueRender(handle);
    })
    .catch(() => continueRender(handle));
};
