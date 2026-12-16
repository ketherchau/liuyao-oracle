// Maintainers only: rewrite references/hexagrams.json from the LiuYao site's data.
//   node scripts/gen.mjs [path to LiuYao/server/src/lib/yijing]
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { pathToFileURL, fileURLToPath } from "node:url";
import { resolve } from "node:path";

const here = fileURLToPath(new URL(".", import.meta.url));
const dir = resolve(process.argv[2] ?? `${here}../../LiuYao/server/src/lib/yijing`);
const dataFile = `${here}../references/hexagrams.json`;
let out = {};
if (existsSync(dir)) {
const load = (f) => import(pathToFileURL(`${dir}/${f}.mjs`));
const { HEXAGRAMS } = await load("hexagram-data");
const { DAXIANG } = await load("extra-data");
const lines = {};
for (const i of [1, 2, 3, 4]) Object.assign(lines, (await load(`lines-${i}`))[`LINES_${i}`]);
const { YONG } = await load("lines-4");

const bits = { 乾: "111", 兌: "110", 離: "101", 震: "100", 巽: "011", 坎: "010", 艮: "001", 坤: "000" }; // bottom line first
const nature = { 乾: "天", 兌: "澤", 離: "火", 震: "雷", 巽: "風", 坎: "水", 艮: "山", 坤: "地" };
const en = ["Creative Force", "Receptive Earth", "Difficult Beginning", "Youthful Learning", "Waiting", "Conflict", "The Army", "Union", "Small Restraint", "Careful Conduct", "Peace", "Standstill", "Fellowship", "Great Possession", "Modesty", "Enthusiasm", "Following", "Repairing Decay", "Approach", "Observation", "Biting Through", "Grace", "Stripping Away", "Return", "Innocence", "Great Accumulation", "Nourishment", "Great Excess", "The Abyss", "Radiance", "Mutual Attraction", "Endurance", "Retreat", "Great Strength", "Progress", "Darkened Light", "The Family", "Opposition", "Obstruction", "Release", "Decrease", "Increase", "Resolution", "Encounter", "Gathering", "Rising", "Exhaustion", "The Well", "Revolution", "The Cauldron", "Thunder", "Keeping Still", "Gradual Progress", "The Marrying Maiden", "Abundance", "The Wanderer", "Gentle Wind", "Joy", "Dispersion", "Limitation", "Inner Truth", "Small Excess", "After Completion", "Before Completion"];
HEXAGRAMS.forEach(([short, up, low, guaci, keyword, summary, advice], i) => {
  const n = i + 1;
  out[bits[low] + bits[up]] = {
    number: n, name: up === low ? `${short}為${nature[up]}` : `${nature[up]}${nature[low]}${short}`,
    en: en[i], upper: up, lower: low, guaci, daxiang: DAXIANG[i], keyword, summary, advice,
    lines: lines[n], ...(YONG[n] && { yong: YONG[n] }),
  };
});
} else {
  // The Chinese layer comes from a private repository (see references/PROVENANCE.md): keep the frozen copy.
  out = JSON.parse(readFileSync(dataFile, "utf8"));
}
const english = JSON.parse(readFileSync(`${here}../references/en.json`, "utf8"));
for (const h of Object.values(out)) {
  const [keyword, summary, advice, lines, yong] = english[h.number - 1];
  if (lines.length !== 6 || Boolean(yong) !== Boolean(h.yong)) throw new Error(`bad English for ${h.number}`);
  h.en_text = { keyword, summary, advice, lines, ...(yong && { yong }) };
}
if (Object.keys(out).length !== 64 || Object.values(out).some((h) => h.lines?.length !== 6)) throw new Error("bad data");
const body = Object.entries(out).map(([k, v]) => `"${k}": ${JSON.stringify(v)}`).join(",\n");
writeFileSync(dataFile, `{\n${body}\n}\n`);
const template = readFileSync(`${here}app.template.html`, "utf8");
writeFileSync(`${here}../assets/oracle-app.html`, template.replace("/*DATA*/null", () => JSON.stringify(out)));
