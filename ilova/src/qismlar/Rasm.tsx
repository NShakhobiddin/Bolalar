import { RASM_BOYI, RASM_ENI, type Sahna } from '../rasmlar'

const UCHQUN = 'M0 -9 L2.4 -2.4 L9 0 L2.4 2.4 L0 9 L-2.4 2.4 L-9 0 L-2.4 -2.4 Z'

/** Varaqning katta rasmi. Bezak uchun: maʼno jumlada beriladi. */
export function Rasm({ sahna }: { sahna: Sahna }) {
  return (
    <svg
      className="rasm"
      viewBox={`0 0 ${RASM_ENI} ${RASM_BOYI}`}
      preserveAspectRatio="xMidYMid meet"
      aria-hidden="true"
      focusable="false"
    >
      <ellipse
        cx={RASM_ENI / 2}
        cy={262}
        rx={sahna.soya.rx}
        ry={sahna.soya.ry}
        className="rasm-soya"
      />
      {sahna.belgilar.map((b, i) => (
        <image key={i} href={b.src} x={b.x} y={b.y} width={b.w} height={b.h} />
      ))}
      {sahna.uchqunlar.map((u, i) => (
        <path
          key={i}
          d={UCHQUN}
          transform={`translate(${u.x} ${u.y}) scale(${u.kattalik})`}
          className="rasm-uchqun"
        />
      ))}
    </svg>
  )
}
