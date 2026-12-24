import { POLAPON } from '../rasmlar'
import { useTil } from '../til'

/** Kontent yuklanayotganda. */
export function Yuklanmoqda() {
  const { t } = useTil()
  return (
    <div className="holat-ekran" role="status">
      <span className="holat-doira tebranish">
        <img src={POLAPON} alt="" />
      </span>
      <p className="yashirin">{t('umumiy.yuklanmoqda')}</p>
    </div>
  )
}

/** Kontent yuklanmadi: sabab va qayta urinish. */
export function YuklashXatosi({ qayta }: { qayta(): void }) {
  const { t } = useTil()
  return (
    <div className="holat-ekran" role="alert">
      <span className="holat-doira">
        <img src={POLAPON} alt="" />
      </span>
      <h2 className="holat-nom">{t('umumiy.xato')}</h2>
      <p className="holat-izoh">{t('umumiy.xato_izoh')}</p>
      <button type="button" className="oddiy-tugma" onClick={qayta}>
        {t('umumiy.qayta')}
      </button>
    </div>
  )
}
