import { useCallback, useEffect, useMemo, useState, type CSSProperties } from 'react'
import { YOSH_NUQTALARI, type Jins, type Soha, type Til } from './kontent'
import { IlovaKonteksti, type IlovaHolati } from './kontekst'
import { saqlash, type Profil as ProfilTuri } from './saqlash'
import { telegram } from './telegram'
import { tarjimaYarat, TilKonteksti, tilniTanla } from './til'
import { bugunToshkent, otganKunlar, sanaOqi, toliqOylar, yoshNuqtasi, yoshYozuvi } from './yosh'
import { Bugun } from './qismlar/Bugun'
import { Yuklanmoqda } from './qismlar/Holatlar'
import { Kirish } from './qismlar/Kirish'
import { Osish } from './qismlar/Osish'
import { Oyin } from './qismlar/Oyin'
import { PastkiMenyu, type Bolim } from './qismlar/PastkiMenyu'
import { Profil } from './qismlar/Profil'
import { Savol } from './qismlar/Savol'
import { Tasdiq } from './qismlar/Tasdiq'
import { XatoXabari } from './qismlar/XatoXabari'

const XABAR_VAQTI_MS = 2600

function useMavzu(): 'kun' | 'tun' {
  const [mavzu, setMavzu] = useState<'kun' | 'tun'>(() => (telegram.tungiMavzu() ? 'tun' : 'kun'))
  useEffect(() => telegram.mavzuniKuzat(() => setMavzu(telegram.tungiMavzu() ? 'tun' : 'kun')), [])
  useEffect(() => {
    document.documentElement.dataset.mavzu = mavzu
  }, [mavzu])
  return mavzu
}

/** Telegram sarlavhasi va brauzer paneli ekran foniga mos boʻlsin: rang tokendan oʻqiladi. */
function useFonRangi(token: string, mavzu: string) {
  useEffect(() => {
    const rang = getComputedStyle(document.documentElement).getPropertyValue(token).trim()
    if (!rang) return
    telegram.fonRangi(rang)
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', rang)
  }, [token, mavzu])
}

export function Ilova() {
  const mavzu = useMavzu()
  const [profil, setProfil] = useState<ProfilTuri | null>(() => saqlash.profilTez())
  const [tekshirildi, setTekshirildi] = useState(() => saqlash.profilTez() !== null)
  const [bolim, setBolim] = useState<Bolim>('bugun')
  const [soha, setSoha] = useState<Soha | null>(null)
  const [profilOchiq, setProfilOchiq] = useState(false)
  const [xatoJoyi, setXatoJoyi] = useState<string | null>(null)
  const [xabar, setXabar] = useState<{ matn: string; kalit: number } | null>(null)
  const [sorov, setSorov] = useState<{ matn: string; ha: string; hal(javob: boolean): void } | null>(null)

  // Kirishda tanlangan til profil yozilguncha shu yerda turadi.
  const [kirishTili, setKirishTili] = useState<Til | null>(null)
  const til = tilniTanla(profil?.til ?? kirishTili ?? telegram.tilKodi())
  const tilHolati = useMemo(() => ({ til, t: tarjimaYarat(til) }), [til])
  const { t } = tilHolati

  useEffect(() => {
    document.documentElement.lang = til
  }, [til])

  // Telegram bulutidagi profil qurilmadagidan yangiroq boʻlishi mumkin.
  useEffect(() => {
    let bekor = false
    saqlash.profil().then((p) => {
      if (bekor) return
      if (p) setProfil((eski) => (eski && eski.yangilangan >= p.yangilangan ? eski : p))
      setTekshirildi(true)
    })
    telegram.tayyor()
    return () => {
      bekor = true
    }
  }, [])

  useEffect(() => {
    if (!xabar) return
    const taymer = window.setTimeout(() => setXabar(null), XABAR_VAQTI_MS)
    return () => window.clearTimeout(taymer)
  }, [xabar])

  const xabarBer = useCallback((matn: string) => setXabar({ matn, kalit: Date.now() }), [])
  const tasdiq = useCallback(
    (matn: string, ha: string) => new Promise<boolean>((hal) => setSorov({ matn, ha, hal })),
    [],
  )
  const profilniOch = useCallback(() => setProfilOchiq(true), [])
  const xatoHaqida = useCallback((joy: string) => setXatoJoyi(joy), [])

  const yangila = useCallback((p: Omit<ProfilTuri, 'v' | 'yangilangan'>) => {
    setProfil({ ...p, v: 1, yangilangan: new Date().toISOString() })
    void saqlash.profilniYoz(p)
  }, [])

  const holat = useMemo<IlovaHolati | null>(() => {
    const tugilgan = profil ? sanaOqi(profil.tugilgan) : null
    if (!profil || !tugilgan) return null
    const bugun = bugunToshkent()
    const oylar = Math.max(0, toliqOylar(tugilgan, bugun))
    const yosh = yoshYozuvi(oylar, t)
    return {
      profil,
      oylar,
      nuqta: yoshNuqtasi(oylar, YOSH_NUQTALARI),
      kun: Math.max(0, otganKunlar(tugilgan, bugun)),
      chip: profil.ism ? t('yosh.chip', { ism: profil.ism, yosh }) : yosh,
      jinsniYoz: (jins: Jins) => yangila({ ...profil, jins }),
      xabarBer,
      tasdiq,
      profilniOch,
      xatoHaqida,
    }
  }, [profil, t, yangila, xabarBer, tasdiq, profilniOch, xatoHaqida])

  // «Bugun» va «Oʻyin» ekrani foni kun sohasining och rangi (docs/konsepsiya.md).
  const fonTokeni = holat && (bolim === 'bugun' || bolim === 'oyin') && soha ? `--${soha}-fon` : '--sut'
  useFonRangi(fonTokeni, mavzu)
  const uslub = {
    '--fon': `var(${fonTokeni})`,
    ...(soha ? { '--sahna-och': `var(--${soha}-och)` } : {}),
  } as CSSProperties

  let ichi
  if (!holat) {
    ichi = tekshirildi ? (
      <Kirish tayyor={(m) => yangila({ ...m, til, ogoh: true })} tilTanla={setKirishTili} />
    ) : (
      <main className="sahifa">
        <Yuklanmoqda />
      </main>
    )
  } else {
    ichi = (
      <IlovaKonteksti.Provider value={holat}>
        {bolim === 'bugun' && <Bugun sohaniBildir={setSoha} />}
        {bolim === 'oyin' && <Oyin sohaniBildir={setSoha} />}
        {bolim === 'savol' && <Savol />}
        {bolim === 'osish' && <Osish />}
        <PastkiMenyu
          faol={bolim}
          tanla={(b) => {
            if (b !== bolim) telegram.titra('tanlov')
            setBolim(b)
          }}
        />
        {profilOchiq && (
          <Profil
            yopish={() => setProfilOchiq(false)}
            yangila={yangila}
            ochirildi={() => {
              setProfilOchiq(false)
              setProfil(null)
              setBolim('bugun')
            }}
          />
        )}
        {xatoJoyi && <XatoXabari joy={xatoJoyi} yopish={() => setXatoJoyi(null)} />}
        {sorov && (
          <Tasdiq
            matn={sorov.matn}
            ha={sorov.ha}
            javob={(j) => {
              setSorov(null)
              sorov.hal(j)
            }}
          />
        )}
      </IlovaKonteksti.Provider>
    )
  }

  return (
    <TilKonteksti.Provider value={tilHolati}>
      <div className="ekran" style={uslub}>
        {ichi}
        <p className={xabar ? 'xabar korinadi' : 'xabar'} role="status" aria-live="polite">
          {xabar?.matn ?? ''}
        </p>
      </div>
    </TilKonteksti.Provider>
  )
}
