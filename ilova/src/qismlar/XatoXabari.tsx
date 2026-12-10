import { useState, type FormEvent } from 'react'
import { useIlova } from '../kontekst'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { Varaqa } from './Varaqa'

const UZUNLIK = 500

/** «Xato haqida xabar»: matn bot orqali tahririyatga boradi (TZ 5.6). */
export function XatoXabari({ joy, yopish }: { joy: string; yopish(): void }) {
  const { t, til } = useTil()
  const { xabarBer } = useIlova()
  const [matn, setMatn] = useState('')
  const [band, setBand] = useState(false)
  const serverBor = telegram.serverBor()

  async function yubor(e: FormEvent) {
    e.preventDefault()
    const toza = matn.trim()
    if (!toza || band) return
    setBand(true)
    try {
      await telegram.server('xato', { matn: toza.slice(0, UZUNLIK), joy, til })
      xabarBer(t('xabar.yuborildi'))
      yopish()
    } catch {
      xabarBer(t('xabar.yuborilmadi'))
      setBand(false)
    }
  }

  return (
    <Varaqa sarlavha={t('xabar.sarlavha')} yopish={yopish}>
      <form className="shakl-blok" onSubmit={yubor}>
        <label className="maydon">
          <span className="maydon-nom">{t('xabar.savol')}</span>
          <textarea
            className="kiritish matn-maydon"
            value={matn}
            maxLength={UZUNLIK}
            rows={5}
            placeholder={t('xabar.namuna')}
            onChange={(e) => setMatn(e.target.value)}
          />
        </label>
        {!serverBor && <p className="eslatma-yozuv">{t('xabar.telegram')}</p>}
        <button type="submit" className="asosiy-tugma" disabled={!serverBor || band || !matn.trim()}>
          {t('xabar.yuborish')}
        </button>
      </form>
    </Varaqa>
  )
}
