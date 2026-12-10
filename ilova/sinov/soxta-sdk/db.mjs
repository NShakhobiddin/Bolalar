// `sdk/db` ning kichik soxtasi: faqat bizning kod ishlatadigan qismi, xotirada.

const SQL = Symbol('sql')

export function sql(qismlar, ...qiymatlar) {
  return { [SQL]: true, qismlar, qiymatlar }
}

function ustun(tur) {
  return (nom, sozlama = {}) => {
    const u = { tur, nom, sozlama, asosiy: false, standart: undefined }
    u.primaryKey = () => ((u.asosiy = true), u)
    u.notNull = () => u
    u.unique = () => u
    u.default = (q) => ((u.standart = q), u)
    return u
  }
}

export const integer = ustun('integer')
export const text = ustun('text')
export const boolean = ustun('boolean')

export function index(nom) {
  return { on: (...ustunlar) => ({ nom, ustunlar }) }
}

export function table(nom, ustunlar, qoshimcha) {
  const t = { __jadval: nom, __ustunlar: ustunlar }
  for (const [kalit, u] of Object.entries(ustunlar)) {
    u.kalit = kalit
    t[kalit] = u
  }
  if (qoshimcha) t.__qoshimcha = qoshimcha(t)
  return t
}

// Shartlar: qator => boolean.
export const eq = (u, q) => (r) => r[u.kalit] === q
export const gt = (u, q) => (r) => r[u.kalit] > q
export const and = (...sh) => (r) => sh.every((s) => s(r))
export const asc = (u) => ({ u, yon: 1 })

class Ombor {
  constructor() {
    this.jadvallar = new Map()
  }
  qatorlar(t) {
    if (!this.jadvallar.has(t.__jadval)) this.jadvallar.set(t.__jadval, [])
    return this.jadvallar.get(t.__jadval)
  }
  tozala() {
    this.jadvallar.clear()
  }
}

export const ombor = new Ombor()

function asosiyKalit(t) {
  return Object.values(t.__ustunlar).find((u) => u.asosiy).kalit
}

function nusxa(r) {
  return r ? { ...r } : r
}

function kutiladigan(bajar) {
  return { then: (hal, rad) => Promise.resolve().then(bajar).then(hal, rad) }
}

function tanlash(proyeksiya) {
  return {
    from(t) {
      const holat = { shart: () => true, tartib: null, chegara: Infinity }
      const ishla = () => {
        let r = ombor.qatorlar(t).filter(holat.shart).map(nusxa)
        if (holat.tartib) r.sort((a, b) => (a[holat.tartib.u.kalit] - b[holat.tartib.u.kalit]) * holat.tartib.yon)
        r = r.slice(0, holat.chegara)
        if (proyeksiya) r = r.map((q) => Object.fromEntries(Object.entries(proyeksiya).map(([k, u]) => [k, q[u.kalit]])))
        return r
      }
      const quruvchi = {
        where: (s) => ((holat.shart = s), quruvchi),
        orderBy: (t2) => ((holat.tartib = t2), quruvchi),
        limit: (n) => ((holat.chegara = n), quruvchi),
        all: async () => ishla(),
        get: async () => ishla()[0] ?? null,
        ...kutiladigan(ishla),
      }
      return quruvchi
    },
  }
}

function standartlar(t, qiymat) {
  const r = {}
  for (const u of Object.values(t.__ustunlar)) {
    if (u.standart !== undefined && !(u.standart && u.standart[SQL])) r[u.kalit] = u.standart
    if (u.standart && u.standart[SQL]) r[u.kalit] = new Date()
  }
  return { ...r, ...qiymat }
}

function qoshish(t) {
  return {
    values(qiymat) {
      const kalit = asosiyKalit(t)
      let ziddiyat = null
      const ishla = () => {
        const qatorlar = ombor.qatorlar(t)
        const bor = qatorlar.find((r) => r[kalit] === qiymat[kalit])
        if (bor) {
          if (!ziddiyat) throw new Error(`UNIQUE constraint failed: ${t.__jadval}.${kalit}`)
          if (ziddiyat.set) Object.assign(bor, ziddiyat.set)
          return { rowsAffected: ziddiyat.set ? 1 : 0 }
        }
        qatorlar.push(standartlar(t, qiymat))
        return { rowsAffected: 1 }
      }
      const quruvchi = {
        onConflictDoNothing: () => ((ziddiyat = {}), quruvchi),
        onConflictDoUpdate: ({ set }) => ((ziddiyat = { set }), quruvchi),
        run: async () => ishla(),
        ...kutiladigan(ishla),
      }
      return quruvchi
    },
  }
}

function ochirish(t) {
  return {
    where(shart) {
      const ishla = () => {
        const qatorlar = ombor.qatorlar(t)
        const qolgan = qatorlar.filter((r) => !shart(r))
        const soni = qatorlar.length - qolgan.length
        ombor.jadvallar.set(t.__jadval, qolgan)
        return { rowsAffected: soni }
      }
      return { run: async () => ishla(), ...kutiladigan(ishla) }
    },
  }
}

export const db = {
  select: tanlash,
  insert: qoshish,
  delete: ochirish,
  async $count(t, shart = () => true) {
    return ombor.qatorlar(t).filter(shart).length
  },
}

export default db
