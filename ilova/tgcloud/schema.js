// Bazada faqat eslatma uchun kerakli narsa turadi (CLAUDE.md, TZ 7.2):
// Telegram ID, til, eslatma holati va qoʻshilgan vaqt. Bola maʼlumoti bu yerga kelmaydi.

import { table, integer, text, boolean, index, sql } from 'sdk/db'

export const obunachilar = table(
  'obunachilar',
  {
    tgId: integer('tg_id').primaryKey(),
    til: text('til').notNull().default('uz'),
    eslatma: boolean('eslatma').notNull().default(false),
    qoshilgan: integer('qoshilgan', { mode: 'timestamp' }).default(sql`(unixepoch())`),
  },
  (t) => ({
    eslatmaIdx: index('idx_obunachilar_eslatma').on(t.eslatma, t.tgId),
  }),
)
