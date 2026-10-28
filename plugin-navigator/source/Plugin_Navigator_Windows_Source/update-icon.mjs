import fs from 'node:fs';
import * as PELibrary from 'pe-library';

// Вшивает appIcon.ico в Windows EXE: заменяет ресурсы RT_ICON (type 3) и
// RT_GROUP_ICON (type 14). Работает как update-version.mjs — через pe-library,
// на любой платформе (в песочнице сборки нет Windows-утилит).
// Использование: node update-icon.mjs INPUT.exe OUTPUT.exe appIcon.ico

const [inputPath, outputPath, icoPath] = process.argv.slice(2);
if (!inputPath || !outputPath || !icoPath) {
  throw new Error('Usage: node update-icon.mjs INPUT.exe OUTPUT.exe appIcon.ico');
}

const ico = fs.readFileSync(icoPath);
if (ico.readUInt16LE(0) !== 0 || ico.readUInt16LE(2) !== 1) {
  throw new Error('Not a valid ICO file (expected icon directory)');
}
const count = ico.readUInt16LE(4);
if (count === 0 || count > 32) throw new Error(`Unexpected ICO entry count: ${count}`);

const entries = [];
for (let i = 0; i < count; i++) {
  const off = 6 + i * 16;
  entries.push({
    width: ico[off] === 0 ? 256 : ico[off],
    height: ico[off + 1] === 0 ? 256 : ico[off + 1],
    colorCount: ico[off + 2],
    reserved: ico[off + 3],
    planes: ico.readUInt16LE(off + 4),
    bitCount: ico.readUInt16LE(off + 6),
    bytesInRes: ico.readUInt32LE(off + 8),
    imageOffset: ico.readUInt32LE(off + 12),
  });
}

// RT_GROUP_ICON: GRPICONDIR + GRPICONDIRENTRY (как ICONDIRENTRY, но вместо
// смещения — 2-байтовый id ресурса RT_ICON).
const group = Buffer.alloc(6 + count * 14);
group.writeUInt16LE(0, 0);
group.writeUInt16LE(1, 2);
group.writeUInt16LE(count, 4);

const exe = PELibrary.NtExecutable.from(fs.readFileSync(inputPath));
const resources = PELibrary.NtExecutableResource.from(exe);

// Убираем старые значки Neutralino, остальное (версия, NEU-ресурсы) не трогаем.
const keep = resources.entries.filter(
  (e) => Number(e.type) !== 3 && Number(e.type) !== 14
);
resources.entries.length = 0;
resources.entries.push(...keep);

entries.forEach((e, i) => {
  const id = 100 + i;
  const bin = ico.subarray(e.imageOffset, e.imageOffset + e.bytesInRes);
  if (bin.length !== e.bytesInRes) throw new Error(`Truncated icon entry ${i}`);
  resources.entries.push({ type: 3, id, lang: 1033, codepage: 0, bin });
  const go = 6 + i * 14;
  group[go] = e.width === 256 ? 0 : e.width;
  group[go + 1] = e.height === 256 ? 0 : e.height;
  group[go + 2] = e.colorCount;
  group[go + 3] = e.reserved;
  group.writeUInt16LE(e.planes, go + 4);
  group.writeUInt16LE(e.bitCount, go + 6);
  group.writeUInt32LE(e.bytesInRes, go + 8);
  group.writeUInt16LE(id, go + 12);
});
resources.entries.push({ type: 14, id: 1, lang: 1033, codepage: 0, bin: group });

resources.outputResource(exe);
fs.writeFileSync(outputPath, Buffer.from(exe.generate()));
console.log(`update-icon: ${count} icon sizes embedded (${entries.map((e) => e.width).join(', ')})`);
