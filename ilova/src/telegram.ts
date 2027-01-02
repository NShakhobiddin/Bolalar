// Telegram Mini Apps SDK oʻrami. Rasmiy hujjat: core.telegram.org/bots/webapps (Bot API 10.1).
// Skript index.html da ulanadi (telegram-web-app.js). Ilova Telegramsiz ham ochiladi
// (brauzer, sinov): unda bu funksiyalar jim turadi yoki brauzer imkoniyatiga oʻtadi.

interface TgFoydalanuvchi {
  id: number
  first_name?: string
  language_code?: string
  allows_write_to_pm?: boolean
}

type Qayta<T> = (xato: unknown, qiymat?: T) => void

interface TgWebApp {
  initData: string
  initDataUnsafe: { user?: TgFoydalanuvchi; start_param?: string }
  version: string
  platform: string
  colorScheme: 'light' | 'dark'
  isVersionAtLeast(v: string): boolean
  ready(): void
  expand(): void
  setHeaderColor(rang: string): void
  setBackgroundColor(rang: string): void
  setBottomBarColor?(rang: string): void
  onEvent(hodisa: string, ishlovchi: () => void): void
  offEvent(hodisa: string, ishlovchi: () => void): void
  openLink(url: string): void
  openTelegramLink?(url: string): void
  enableVerticalSwipes?(): void
  disableVerticalSwipes?(): void
  requestWriteAccess?(qayta?: (ruxsat: boolean) => void): void
  BackButton: { show(): void; hide(): void; onClick(f: () => void): void; offClick(f: () => void): void }
  HapticFeedback: {
    impactOccurred(uslub: 'light' | 'medium' | 'heavy' | 'rigid' | 'soft'): void
    notificationOccurred(tur: 'error' | 'success' | 'warning'): void
    selectionChanged(): void
  }
  CloudStorage: {
    setItem(kalit: string, qiymat: string, qayta?: Qayta<boolean>): void
    getItem(kalit: string, qayta: Qayta<string>): void
    removeItems(kalitlar: string[], qayta?: Qayta<boolean>): void
    getKeys(qayta: Qayta<string[]>): void
  }
  Serverless?: {
    call(nom: string, kirish?: unknown, qayta?: (xato: ServerXatosi | null, natija?: unknown) => void): void
  }
}

export interface ServerXatosi extends Error {
  type?: string
  status?: number
  parameters?: Record<string, unknown>
}

declare global {
  interface Window {
    Telegram?: { WebApp?: TgWebApp }
  }
}

const tg: TgWebApp | undefined = typeof window !== 'undefined' ? window.Telegram?.WebApp : undefined

/** Haqiqatan Telegram ichidamiz: brauzerda skript yuklansa ham initData boʻsh boʻladi. */
const ichida = Boolean(tg && tg.initData && tg.platform !== 'unknown')

function kamida(versiya: string): boolean {
  return ichida && tg!.isVersionAtLeast(versiya)
}

function urin(ish: () => void): void {
  try {
    ish()
  } catch (xato) {
    if (import.meta.env.DEV) console.warn('Telegram:', xato)
  }
}

const orqalar: (() => void)[] = []

export const telegram = {
  ichida,

  /** Interfeys chizilgach chaqiriladi: Telegram yuklanish belgisini yashiradi. */
  tayyor(): void {
    if (!ichida) return
    urin(() => {
      tg!.ready()
      tg!.expand()
    })
  },

  foydalanuvchi(): TgFoydalanuvchi | null {
    return ichida ? (tg!.initDataUnsafe.user ?? null) : null
  },

  tilKodi(): string | null {
    return this.foydalanuvchi()?.language_code ?? (typeof navigator !== 'undefined' ? navigator.language : null)
  },

  /** Telegram mavzusi; Telegramsiz: qurilma sozlamasi. */
  tungiMavzu(): boolean {
    if (ichida) return tg!.colorScheme === 'dark'
    return typeof matchMedia !== 'undefined' && matchMedia('(prefers-color-scheme: dark)').matches
  },

  mavzuniKuzat(ishlovchi: () => void): () => void {
    if (ichida) {
      tg!.onEvent('themeChanged', ishlovchi)
      return () => tg!.offEvent('themeChanged', ishlovchi)
    }
    const sorov = matchMedia('(prefers-color-scheme: dark)')
    sorov.addEventListener('change', ishlovchi)
    return () => sorov.removeEventListener('change', ishlovchi)
  },

  /**
   * Ona ilovaga qaytganda: Telegram uni yopmay yigʻib qoʻyadi (`activated`, Bot API 8.0),
   * telefon ekrani oʻchib yonganda esa sahifa qayta koʻrinadi.
   */
  qaytganda(ishlovchi: () => void): () => void {
    const korindi = () => document.visibilityState === 'visible' && ishlovchi()
    document.addEventListener('visibilitychange', korindi)
    window.addEventListener('pageshow', korindi)
    if (ichida) tg!.onEvent('activated', ishlovchi)
    return () => {
      document.removeEventListener('visibilitychange', korindi)
      window.removeEventListener('pageshow', korindi)
      if (ichida) tg!.offEvent('activated', ishlovchi)
    }
  },

  /** Telegram sarlavhasi va pastki paneli ekran foniga mos boʻlsin. */
  fonRangi(rang: string): void {
    if (!kamida('6.1') || !/^#[0-9a-f]{6}$/i.test(rang)) return
    urin(() => {
      tg!.setHeaderColor(rang)
      tg!.setBackgroundColor(rang)
      if (kamida('7.10')) tg!.setBottomBarColor?.(rang)
    })
  },

  /**
   * Pastga surib Mini Appni yopish (Bot API 7.7+). Sana gʻildiragi ochiq turganda oʻchiriladi:
   * aylantirish shu harakat bilan toʻqnashadi. Sarlavhadan surib yopish baribir ishlaydi.
   */
  vertikalSurish(yoq: boolean): void {
    if (!kamida('7.7')) return
    urin(() => (yoq ? tg!.enableVerticalSwipes?.() : tg!.disableVerticalSwipes?.()))
  },

  /** Telegram sarlavhasidagi «Orqaga» tugmasi. Oxirgi ulangani ishlaydi; u uzilsa, oldingisi qaytadi yoki tugma yashirinadi. */
  orqaga(ishlovchi: () => void): () => void {
    if (!kamida('6.1')) return () => {}
    const ol = () => urin(() => orqalar.length && tg!.BackButton.offClick(orqalar[orqalar.length - 1]))
    const qoy = () => urin(() => {
      if (!orqalar.length) return tg!.BackButton.hide()
      tg!.BackButton.onClick(orqalar[orqalar.length - 1])
      tg!.BackButton.show()
    })
    ol()
    orqalar.push(ishlovchi)
    qoy()
    return () => {
      ol()
      orqalar.splice(orqalar.lastIndexOf(ishlovchi), 1)
      qoy()
    }
  },

  /** Yengil titrash: varaq almashganda va tanlov oʻzgarganda. */
  titra(tur: 'tanlov' | 'yengil' | 'tayyor' = 'tanlov'): void {
    if (!kamida('6.1')) return
    urin(() => {
      if (tur === 'tanlov') tg!.HapticFeedback.selectionChanged()
      else if (tur === 'yengil') tg!.HapticFeedback.impactOccurred('light')
      else tg!.HapticFeedback.notificationOccurred('success')
    })
  },

  havolaniOch(url: string): void {
    if (ichida) urin(() => tg!.openLink(url))
    else window.open(url, '_blank', 'noopener')
  },

  /** Telegram akkaunti bilan suhbat: ilova yopilmaydi (Bot API 7.0 dan). */
  suhbatniOch(akkaunt: string): void {
    const url = `https://t.me/${akkaunt}`
    if (ichida && tg!.openTelegramLink) urin(() => tg!.openTelegramLink!(url))
    else this.havolaniOch(url)
  },

  /** Bot xabar yubora olishi uchun ruxsat (eslatma yoqilganda). */
  yozishRuxsati(): Promise<boolean> {
    if (this.foydalanuvchi()?.allows_write_to_pm) return Promise.resolve(true)
    if (!kamida('6.9') || !tg!.requestWriteAccess) return Promise.resolve(false)
    return new Promise((hal) => {
      try {
        tg!.requestWriteAccess!((ruxsat) => hal(Boolean(ruxsat)))
      } catch {
        hal(false)
      }
    })
  },

  /** Telegram CloudStorage (Bot API 6.9+): har foydalanuvchiga 1024 kalit, qiymat 4096 belgigacha. */
  bulut(): TgWebApp['CloudStorage'] | null {
    return kamida('6.9') ? tg!.CloudStorage : null
  },

  serverBor(): boolean {
    return ichida && typeof tg!.Serverless?.call === 'function'
  },

  /** Telegram Serverless endpointini chaqiradi; initData ni platforma oʻzi yuboradi va tekshiradi. */
  server<T>(nom: string, kirish: Record<string, unknown> = {}): Promise<T> {
    return new Promise((hal, rad) => {
      if (!this.serverBor()) {
        rad(new Error('Telegram Serverless mavjud emas'))
        return
      }
      try {
        tg!.Serverless!.call(nom, kirish, (xato, natija) => {
          if (xato) rad(xato)
          else hal(natija as T)
        })
      } catch (xato) {
        rad(xato)
      }
    })
  },
}
