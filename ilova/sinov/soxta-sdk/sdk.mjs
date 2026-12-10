// `sdk` ning kichik soxtasi: api chaqiruvlarini yozib boradi, kv/cache xotirada.

import { db } from './db.mjs'

export { db }

export class BotApiError extends Error {
  constructor(code, description, parameters = {}) {
    super(description)
    this.code = code
    this.description = description
    this.parameters = parameters
  }
}

export class EndpointError extends Error {
  constructor(description, parameters = {}) {
    super(description)
    this.description = description
    this.parameters = parameters
  }
}

export class TaskError extends Error {}

/** Sinov holati: chaqiruvlar roʻyxati va soxta javoblar. */
export const holat = {
  chaqiruvlar: [],
  navbat: [],
  /** (usul, params) => BotApiError | undefined — xato qaytarsa, chaqiruv shu xato bilan tushadi. */
  xatolar: null,
  tozala() {
    this.chaqiruvlar = []
    this.navbat = []
    this.xatolar = null
    kv._xarita.clear()
    cache._xarita.clear()
  },
  yuborilgan() {
    return this.chaqiruvlar.filter((c) => c.usul === 'sendMessage').map((c) => c.params)
  },
}

export const api = new Proxy(
  {},
  {
    get(_, usul) {
      return async (params = {}) => {
        const xato = holat.xatolar?.(usul, params)
        if (xato) throw xato
        holat.chaqiruvlar.push({ usul, params })
        if (usul === 'getMe') return { id: 1, is_bot: true, username: 'polaponim_bot' }
        if (usul === 'sendMessage') return { message_id: holat.chaqiruvlar.length, chat: { id: params.chat_id } }
        return true
      }
    },
  },
)

function ombor() {
  const xarita = new Map()
  const tirik = (k) => xarita.get(k)
  return {
    _xarita: xarita,
    async get(k) {
      return tirik(k) ?? null
    },
    async set(k, q) {
      xarita.set(k, q)
      return true
    },
    async add(k, q) {
      if (xarita.has(k)) return false
      xarita.set(k, q)
      return true
    },
    async delete(k) {
      return xarita.delete(k)
    },
    async incr(k, d = 1) {
      const yangi = (xarita.get(k) ?? 0) + d
      xarita.set(k, yangi)
      return yangi
    },
  }
}

export const kv = ombor()
export const cache = ombor()

export const tasks = {
  async enqueue(nom, kirish = {}, sozlama = {}) {
    holat.navbat.push({ nom, kirish, sozlama })
  },
}
