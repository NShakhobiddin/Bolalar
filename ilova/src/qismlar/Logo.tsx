import toliq from '../../../dizayn/logo/polaponim-logo.svg?raw'
import yozuv from '../../../dizayn/logo/polaponim-yozuv.svg?raw'
import { useTil } from '../til'

/**
 * Polaponim logosi: fayllar dizayn/logo dan oʻzgarishsiz olinadi (CLAUDE.md).
 * SVG sahifa ichiga qoʻyiladi, shunda harflar rangi mavzuga ergashadi (uslub.css, .logo).
 */
export function Logo({ tur = 'toliq' }: { tur?: 'toliq' | 'yozuv' }) {
  const { t } = useTil()
  return (
    <span
      className={`logo logo-${tur}`}
      role="img"
      aria-label={t('ilova.nom')}
      dangerouslySetInnerHTML={{ __html: tur === 'yozuv' ? yozuv : toliq }}
    />
  )
}
