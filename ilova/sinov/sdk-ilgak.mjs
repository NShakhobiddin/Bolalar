const XARITA = {
  sdk: new URL('./soxta-sdk/sdk.mjs', import.meta.url).href,
  'sdk/db': new URL('./soxta-sdk/db.mjs', import.meta.url).href,
}

export async function resolve(nom, kontekst, keyingi) {
  if (nom in XARITA) return { url: XARITA[nom], shortCircuit: true }
  return keyingi(nom, kontekst)
}
