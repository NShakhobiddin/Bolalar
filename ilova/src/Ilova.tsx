import { useCallback, useEffect, useMemo, useState, type CSSProperties } from 'react'
import { YOSH_NUQTALARI, type Jins, type Til } from './kontent'
import { IlovaKonteksti, type IlovaHolati, type ProfilJoyi } from './kontekst'
import { KorinishKonteksti, korinishCss } from './qahramon'
import { saqlash, type Profil as ProfilTuri } from './saqlash'
import { telegram } from './telegram'
import { tarjimaYarat, TilKonteksti, tilniTanla } from './til'
import { bugunToshkent, keyingiMarra, kunQismi, otganKunlar, sanaMatni, sanaOqi, toliqOylar, yoshNuqtasi, yoshToliq } from './yosh'
import { Bugun } from './qismlar/Bugun'
import { Himoya, Yuklanmoqda } from './qismlar/Holatlar'
import { Kirish } from './qismlar/Kirish'
import { Osish } from './qismlar/Osish'
import { Oyin } from './qismlar/Oyin'
import { PastkiMenyu, type Bolim } from './qismlar/PastkiMenyu'
import { Profil } from './qismlar/Profil'
import { Savol, savolniYukla } from './qismlar/Savol'
import { Tasdiq } from './qismlar/Tasdiq'
import { XatoXabari } from './qismlar/XatoXabari'

const XABAR_VAQTI_MS = 2600
/** «Bugun» chizilib boʻlgach «Savol» javoblari oldindan olinadi: internet uzilsa ham ochilsin. */
const SAVOL_KUTISH_MS = 3000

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

const hozir = () => `${sanaMatni(bugunToshkent())} ${kunQismi()}`

/** Bugungi sana va kun qismi. Ilova ertasiga yopilmagan holda ochilsa ham, yangi kunning kartasi chiqadi. */
function useHozir(): string {
  const [vaqt, setVaqt] = useState(hozir)
  useEffect(() => telegram.qaytganda(() => setVaqt(hozir())), [])
  return vaqt
}

export function Ilova() {
  const mavzu = useMavzu()
  const vaqt = useHozir()
  const [profil, setProfil] = useState<ProfilTuri | null>(() => saqlash.profilTez())
  const [tekshirildi, setTekshirildi] = useState(() => saqlash.profilTez() !== null)
  const [bolim, setBolim] = useState<Bolim>('bugun')
  const [profilOyna, setProfilOyna] = useState<{ joy?: ProfilJoyi } | null>(null)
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

  const profilTili = profil?.til
  useEffect(() => {
    if (!profilTili) return
    void saqlash.botgaTil(profilTili)
    const taymer = window.setTimeout(() => void savolniYukla(profilTili).catch(() => {}), SAVOL_KUTISH_MS)
    return () => window.clearTimeout(taymer)
  }, [profilTili])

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
  const profilniOch = useCallback((joy?: ProfilJoyi) => setProfilOyna({ joy }), [])
  const bolimgaOt = useCallback((b: Bolim) => {
    telegram.titra('tanlov')
    setBolim(b)
  }, [])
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
    return {
      profil,
      tugilgan,
      oylar,
      nuqta: yoshNuqtasi(oylar, YOSH_NUQTALARI),
      kun: Math.max(0, otganKunlar(tugilgan, bugun)),
      yosh: yoshToliq(tugilgan, bugun, t),
      marra: keyingiMarra(tugilgan, bugun),
      jinsniYoz: (jins: Jins) => yangila({ ...profil, jins }),
      xabarBer,
      tasdiq,
      profilniOch,
      xatoHaqida,
    }
    // `vaqt`: kun almashsa, yosh va kunlik karta qayta hisoblanadi.
  }, [profil, vaqt, t, yangila, xabarBer, tasdiq, profilniOch, xatoHaqida])

  const korinish = korinishCss(profil?.korinish, profil?.jins, mavzu === 'tun')

  // Kirish ekrani tepasida nastarin osmon: Telegram sarlavhasi shunga ulanadi.
  const fonTokeni = !holat ? '--osmon-tepa' : '--sahifa'
  useFonRangi(fonTokeni, mavzu)
  const uslub = { '--fon': `var(${fonTokeni})` } as CSSProperties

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
        <Himoya key={bolim}>
          {bolim === 'bugun' && <Bugun key={holat.kun} oyingaOt={() => bolimgaOt('oyin')} />}
          {bolim === 'oyin' && <Oyin key={holat.kun} />}
          {bolim === 'savol' && <Savol />}
          {bolim === 'osish' && <Osish />}
        </Himoya>
        <PastkiMenyu
          faol={bolim}
          tanla={(b) => b !== bolim && bolimgaOt(b)}
        />
        {profilOyna && (
          <Profil
            joy={profilOyna.joy}
            yopish={() => setProfilOyna(null)}
            yangila={yangila}
            ochirildi={() => {
              setProfilOyna(null)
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
        <KorinishKonteksti.Provider value={korinish}>{ichi}</KorinishKonteksti.Provider>
        <p className={xabar ? 'xabar korinadi' : 'xabar'} role="status" aria-live="polite">
          {xabar?.matn ?? ''}
        </p>
      </div>
    </TilKonteksti.Provider>
  )
}
