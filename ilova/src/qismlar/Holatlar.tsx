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

/** Kontent yuklanmadi: sabab va qayta urinish. `tez`: «Savol»da tez yordam raqami ham koʻrinadi. */
export function YuklashXatosi({ qayta, tez }: { qayta(): void; tez?: boolean }) {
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
      {tez && <p className="holat-izoh">{t('savol.topilmadi_izoh')}</p>}
    </div>
  )
}
