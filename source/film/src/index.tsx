import React from 'react';
import {AbsoluteFill, Composition, Easing, Img, continueRender, delayRender, interpolate, registerRoot, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const STEP = 70, SHIFT = 24, W = 1080, H = 560;
const P = [
  {n: 'PERFORMA ITPLN', r: 'Intern · PRP ITPLN', f: '29 KPI indicators, 22 work units, and 71 automated tests', t: 'React · Node.js · SQLite', i: 'performa.jpg', bg: '#2F5BEA', c: '#FFFFFF', h: '#FFD54A'},
  {n: 'Warehouse Material Return', r: 'Intern · PLN ULP Tabing', f: 'Web and Android app with an official PLN award', t: 'React · TypeScript · Firebase', i: 'pln-award.jpg', bg: '#141414', c: '#F1F0EC', h: '#8EE59B'},
  {n: 'GridForecast', r: 'Machine learning', f: 'Demand projected to 2050 from simulated data', t: 'Python · scikit-learn · Next.js', i: 'gridforecast.jpg', bg: '#FFD54A', c: '#111111', h: '#B3261E'},
  {n: 'Sistem Pakar Listrik', r: 'Expert system', f: 'Home electricity audit with 9 fuzzy logic rules', t: 'React · Vite · Recharts', i: 'sistem-pakar-listrik.jpg', bg: '#157A40', c: '#FFFFFF', h: '#FFD54A'},
  {n: 'BakeryStore', r: 'Full-stack web app', f: 'Real-time catalog and protected admin dashboard', t: 'React · Vite · Firebase', i: 'bakerystore.jpg', bg: '#C2306F', c: '#FFFFFF', h: '#FFE27A'},
  {n: 'Pamantiak Web', r: 'Event platform', f: 'Alumni reunion sign-up with a live admin panel', t: 'Next.js · TypeScript · Firebase', i: 'pamantiak.jpg', bg: '#0B5C8E', c: '#FFFFFF', h: '#FFD54A'},
];
const wait = delayRender('fonts');
Promise.all([['U', 'unbounded', '900'], ['J', 'plus-jakarta-sans', '600'], ['M', 'jetbrains-mono', '700']].map(([n, f, w]) =>
  new FontFace(n, `url(${staticFile(f + '.woff2')})`, {weight: w}).load().then((x) => (document as any).fonts.add(x)))).then(() => continueRender(wait));

const Star: React.FC<{s: number; c: string; r: number}> = ({s, c, r}) => (
  <svg width={s} height={s} viewBox="-10 -10 20 20" style={{transform: `rotate(${r}deg)`, flex: 'none'}}><path d="M0-10Q1.4-1.4 10 0 1.4 1.4 0 10-1.4 1.4-10 0-1.4-1.4 0-10Z" fill={c} /></svg>
);

const Card: React.FC<{k: number; f: number}> = ({k, f}) => {
  const {fps} = useVideoConfig();
  const p = P[k];
  const s = (d: number, damping = 15, stiffness = 120) => f - d > 26 ? 1 : spring({frame: f - d, fps, config: {damping, stiffness, mass: 0.7}});
  const up = s(0, 18, 130), img = s(4, 12, 110);
  const ease = Easing.bezier(0.16, 1, 0.3, 1);
  const rise = (d: number) => interpolate(f, [d, d + 11], [110, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const words = p.n.split(' ');
  const size = p.n.length > 20 ? 44 : p.n.length > 13 ? 54 : 58;
  let ci = 0;
  return (
    <AbsoluteFill style={{transform: `translateY(${(1 - up) * (H + 60)}px) rotate(${(1 - up) * 3}deg)`}}>
      <div style={{position: 'absolute', left: 36 + k * 150, top: 0, width: 180, height: 46, background: p.bg, clipPath: 'polygon(0 0,84% 0,100% 100%,0 100%)', color: p.c, font: '700 17px M', padding: '13px 18px', boxSizing: 'border-box'}}>PROJECT 0{k + 1}</div>
      <div style={{position: 'absolute', inset: '44px 0 0 0', background: p.bg, color: p.c, overflow: 'hidden'}}>
        <div style={{position: 'absolute', left: 48, top: 40, width: 480, height: 440, display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
          <div style={{display: 'flex', alignItems: 'center', gap: 12, font: '700 20px M', textTransform: 'uppercase', opacity: s(5)}}><Star s={22} c={p.h} r={Math.min(f, 24) * 7.5} />{p.r}</div>
          <div style={{font: `900 ${size}px/1.02 U`, letterSpacing: -2, margin: '20px 0 22px'}}>
            {words.map((w, wi) => (
              <span key={wi} style={{display: 'inline-block', whiteSpace: 'nowrap', overflow: 'hidden', verticalAlign: 'bottom', paddingBottom: 8, marginRight: 16}}>
                {[...w].map((ch, i) => { const d = 5 + ci++ * 0.55; return <span key={i} style={{display: 'inline-block', transform: `translateY(${rise(d)}%)`}}>{ch}</span>; })}
              </span>))}
          </div>
          <div style={{overflow: 'hidden'}}><div style={{font: '600 28px/1.32 J', transform: `translateY(${rise(13)}%)`}}>{p.f}</div></div>
          <div style={{height: 5, width: 120 * s(16), background: p.h, margin: '24px 0 18px'}} />
          <div style={{font: '700 20px M', opacity: s(18)}}>{p.t}</div>
        </div>
        <div style={{position: 'absolute', left: 0, bottom: 0, height: 9, width: `${(Math.min(f, STEP) / STEP) * 100}%`, background: p.h}} />
        <div style={{position: 'absolute', left: 560, top: 74, width: 480, transform: `translate(${(1 - img) * 420}px,0px) rotate(${(k % 2 ? -2.6 : 2.6) + (1 - img) * 16}deg)`}}>
          <div style={{background: '#fff', padding: 9, boxShadow: '0 22px 40px rgba(0,0,0,.28)'}}>
            <div style={{height: 306, overflow: 'hidden'}}><Img src={staticFile(p.i)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'left top', transform: `scale(${1.09 - 0.09 * Math.min(1, s(6, 200, 60))})`, transformOrigin: '0% 0%'}} /></div>
          </div>
          {[-1, 1].map((z) => <div key={z} style={{position: 'absolute', top: -14, [z < 0 ? 'left' : 'right']: -26, width: 92, height: 30, background: 'rgba(225,222,212,.88)', transform: `rotate(${z * 38}deg) scaleX(${s(12 + z * 2, 12, 200)})`}} />)}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Film: React.FC = () => {
  const t = (useCurrentFrame() + SHIFT) % (STEP * P.length);
  const k = Math.floor(t / STEP), f = t % STEP, prev = (k + P.length - 1) % P.length;
  const back = interpolate(f, [0, 16], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: '#F1F0EC'}}>
      {f < 24 && <AbsoluteFill style={{transform: `scale(${1 - back * 0.06})`, filter: `brightness(${1 - back * 0.25})`}}><Card k={prev} f={STEP + f} /></AbsoluteFill>}
      <Card k={k} f={f} />
    </AbsoluteFill>
  );
};
registerRoot(() => <Composition id="projects" component={Film} width={W} height={H} fps={24} durationInFrames={STEP * P.length} />);
