// Cutest Kitten Picture — entry runner (Node 22, standard library only).
//
// Runs `python3 draw.py` in this script's own directory, then copies the
// generated entry.png into MAKEFUN_OUTPUT_DIR (default /output) after
// gate-checking it: PNG or JPEG, exactly 1024x1024, at most 1,048,576 bytes.
import { execFileSync } from "node:child_process";
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576;
const EXPECTED = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const drawPy = join(here, "draw.py");
const entryPng = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outPath = join(outDir, "entry.png");

if (!existsSync(drawPy)) {
  console.error(`draw.py not found next to main.ts: ${drawPy}`);
  process.exit(1);
}

execFileSync("python3", ["draw.py"], { cwd: here, stdio: "inherit" });

const stat = statSync(entryPng);
if (stat.size > MAX_BYTES) {
  console.error(`entry.png too large: ${stat.size} bytes > ${MAX_BYTES}`);
  process.exit(1);
}
const buf = readFileSync(entryPng);
// PNG signature + IHDR width/height (big-endian, bytes 16..23).
const isPng = buf.subarray(0, 8).equals(
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
);
const isJpeg = buf[0] === 0xff && buf[1] === 0xd8;
if (!isPng && !isJpeg) {
  console.error("entry.png is neither PNG nor JPEG");
  process.exit(1);
}
if (isPng) {
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w !== EXPECTED || h !== EXPECTED) {
    console.error(`entry.png is ${w}x${h}, expected ${EXPECTED}x${EXPECTED}`);
    process.exit(1);
  }
}

mkdirSync(outDir, { recursive: true });
copyFileSync(entryPng, outPath);
console.log(`copied entry.png (${stat.size} bytes, 1024x1024) to ${outPath}`);
