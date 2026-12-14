const fs = require("node:fs"),
  assert = require("node:assert/strict");
const source = fs
  .readFileSync(__dirname + "/index.html", "utf8")
  .split("<script>")[1]
  .split("</script>")[0];
new Function(source);
const { tempo, harmony } = new Function(
  source.slice(
    source.indexOf("function tempo"),
    source.indexOf("function draw"),
  ) + ";return {tempo,harmony}",
)();
for (const [hz, key, chord] of [
  [[261.63, 329.63, 392], "C major", "C"],
  [[220, 261.63, 329.63], "A minor", "Am"],
  [[], null, "—"],
]) {
  const x = Float32Array.from(
    { length: 96000 },
    (_, i) =>
      0.25 *
      Math.exp((-6 * (i % 6000)) / 12000) *
      hz.reduce((s, f) => s + Math.sin((2 * Math.PI * f * i) / 12000), 0),
  );
  const result = harmony(x, 12000);
  console.log(tempo(x, 12000), result);
  assert.equal(result.key, key);
  assert.deepEqual(result.timeline, Array(4).fill(chord));
  assert.equal(tempo(x, 12000), hz.length ? 120 : null);
}
for (const bpm of [100, 120, 150, 160, 180]) {
  const interval = Math.round((12000 * 60) / bpm);
  const x = Float32Array.from({ length: 144000 }, (_, i) =>
    i % interval < 40 ? 1 : 0,
  );
  console.log(bpm, tempo(x, 12000));
  assert.ok(Math.abs(tempo(x, 12000) - bpm) < 2, bpm);
}
