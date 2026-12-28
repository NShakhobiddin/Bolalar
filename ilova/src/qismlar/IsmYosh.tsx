import { useIlova } from '../kontekst'
import { useTil } from '../til'

/** «Asal, 15 oy 12 kunlik». Joy yetmasa ism qisqaradi, yosh doim toʻliq koʻrinadi. */
export function IsmYosh() {
  const { t } = useTil()
  const { profil, yosh } = useIlova()
  if (!profil.ism) return yosh
  return (
    <span className="ism-yosh">
      <span>{t('yosh.ismli', { ism: profil.ism, yosh: '' }).trim()}</span>
      <span> {yosh}</span>
    </span>
  )
}
