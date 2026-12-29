// Draws one picture with the WebAssembly build and prints its fingerprint:
//   node web/check.mjs sanguine.wasm sdxs-512.sanguine "a red fox in the snow" 7 512x512
import { createHash } from 'node:crypto'
import { openSync, readFileSync, readSync, fstatSync } from 'node:fs'
import { load } from './sanguine.mjs'

const [wasm, model, sentence, seed = '1', size = '512x512'] = process.argv.slice(2)
const file = openSync(model)
function* chunks() {
  const buffer = new Uint8Array(1 << 26)
  for (let n; (n = readSync(file, buffer)) > 0; ) yield buffer.subarray(0, n)
}
const sanguine = await load(readFileSync(wasm), { size: fstatSync(file).size, chunks: chunks() })
const [width, height] = size.split('x').map(Number)
const start = performance.now()
const { rgb } = sanguine.draw(sentence, { seed, width, height })
console.log(`fingerprint  ${createHash('sha256').update(rgb).digest('hex').slice(0, 16)}`)
console.log(`time         ${((performance.now() - start) / 1000).toFixed(1)} s`)
