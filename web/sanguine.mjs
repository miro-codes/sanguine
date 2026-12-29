// Sanguine for JavaScript. The same pictures as everywhere else, in Node and in browsers.
//
//   const sanguine = await load(wasmBytes, modelBytes)
//   const { width, height, rgb } = sanguine.draw('a red fox in the snow', { seed: 7 })

/**
 * @param {BufferSource} wasm   the bytes of sanguine.wasm
 * @param {Uint8Array | { size: number, chunks: Iterable<Uint8Array> }} model
 *   the bytes of sdxs-512.sanguine, whole or in pieces, so that they need not be in memory twice
 */
export async function load(wasm, model) {
  const { instance } = await WebAssembly.instantiate(wasm, {})
  const e = instance.exports
  e.__wasm_call_ctors?.()
  const room = (bytes) => {
    const at = e.blood_alloc(bytes, 16) >>> 0
    if (!at) throw new Error('Sanguine: out of memory')
    return at
  }
  const size = model.size ?? model.length
  const file = room(size)
  let at = file
  for (const piece of model.chunks ?? [model]) {
    new Uint8Array(e.memory.buffer, at, piece.length).set(piece)
    at += piece.length
  }
  return {
    /** Draws one picture. This takes a while and blocks, so in a browser call it from a worker. */
    draw(sentence, { seed = 1, width = 512, height = 512 } = {}) {
      const text = new TextEncoder().encode(sentence)
      const words = room(text.length || 1)
      new Uint8Array(e.memory.buffer, words, text.length).set(text)
      const bytes = width * height * 3
      const out = room(bytes)
      try {
        const answer = e.sanguine_draw(file, size, words, text.length, BigInt(seed), BigInt(width), BigInt(height), out, bytes)
        if (answer !== 0) throw new Error('Sanguine: broken model file, or a size that is not a multiple of 64 up to 2048')
        return { width, height, rgb: new Uint8Array(e.memory.buffer, out, bytes).slice() }
      } finally {
        e.blood_free(words, text.length || 1)
        e.blood_free(out, bytes)
      }
    },
  }
}
