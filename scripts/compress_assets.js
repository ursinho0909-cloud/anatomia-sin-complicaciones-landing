const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

const ASSETS = path.join(__dirname, '..', 'assets');

const TARGETS = [
  // mapas verticais — manter PNG (são vetoriais flat com bordas/texto, JPG quebra)
  { file: 'mm-es-craneo.png',       maxW: 900, format: 'png', quality: 80 },
  { file: 'mm-es-celula.png',       maxW: 900, format: 'png', quality: 80 },
  { file: 'mm-es-columna.png',      maxW: 900, format: 'png', quality: 80 },
  { file: 'mm-es-neurona.png',      maxW: 900, format: 'png', quality: 80 },
  { file: 'mm-es-mb-superior.png',  maxW: 900, format: 'png', quality: 80 },
  { file: 'mm-es-sangre.png',       maxW: 900, format: 'png', quality: 80 },
  { file: 'mm-es-abdomen.png',      maxW: 900, format: 'png', quality: 80 },
  // covers — manter PNG
  { file: 'hero-kit.png',           maxW: 900, format: 'png', quality: 80 },
  { file: 'premium-cover.png',      maxW: 900, format: 'png', quality: 80 },
];

(async () => {
  for (const t of TARGETS) {
    const src = path.join(ASSETS, t.file);
    if (!fs.existsSync(src)) { console.log('SKIP', t.file); continue; }
    const buf = fs.readFileSync(src);
    const sizeBefore = (buf.length / 1024).toFixed(0);
    const tmp = src + '.tmp';
    let pipeline = sharp(buf).resize({ width: t.maxW, withoutEnlargement: true });
    if (t.format === 'png') pipeline = pipeline.png({ compressionLevel: 9, palette: true, quality: t.quality });
    else pipeline = pipeline.jpeg({ quality: t.quality, mozjpeg: true });
    await pipeline.toFile(tmp);
    fs.renameSync(tmp, src);
    const sizeAfter = (fs.statSync(src).size / 1024).toFixed(0);
    console.log(`${t.file.padEnd(28)} ${sizeBefore}KB → ${sizeAfter}KB`);
  }
})().catch(e => { console.error(e); process.exit(1); });
