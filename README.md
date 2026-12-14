# Prompt Groove

A local-first music prompt editor and reference-track sketchpad. Japanese interface, English prompt output. No server, account, API key, or runtime dependencies. Independent of Suno and OpenAI.

**Quick start** — Download index.html and open it in a desktop browser. Choose a lead instrument, a responding instrument and a relationship, then select 「3つの欄を生成」. Compare versions before changing your arrangement. Generation uses editable templates and does not synthesize music.

## 使い方

1. index.html を保存してブラウザで開く。初期サンプルは自由に編集できます。
2. 任意で「音源を選択」。推定値を設定に反映し、必要に応じて修正します。再生しながら「＋ 現在位置」を押すと、曲の構成を時刻付きで記録できます。
3. ジャンル、楽器、掛け合い、歌唱などを指定して3欄を生成。歌詞は手入力です。再生成前に現在の版を保存してください。
4. My Taste、Style、Lyrics / Meta を個別にコピー。文字数の目安は 2000 / 1000 / 5000 です。利用先の公式制限を自動取得する機能はありません。
5. 編集履歴には設定と3欄を保存します。区間記録は TXT に書き出してください。別の音源を選ぶか画面を閉じると記録は消えます。

## Audio and privacy

The browser decodes the entire file (4 seconds minimum, 35 MiB maximum). Prefer short clips to limit memory use. The waveform and estimates cover the first 60 seconds of channel one. Playback and manual section markers cover the full track. Energy autocorrelation suggests 60–200 BPM. Semitone measurements are reduced to pitch classes for major/minor key and two-second triad estimates. Half/double tempo, sparse beats, modulation, extensions, percussion and detuning can mislead these heuristics. The tests use synthetic signals. Accuracy on recorded music is unknown.

No network requests. Saved versions use localStorage in the current browser profile. File URLs and private browsing may limit persistence. Export text before closing. Audio stays in memory and is excluded from history and downloads.

## Development

Run `node test-audio.cjs` for synthetic pulses, chords and silence. For the browser smoke test, install Python 3 and Playwright with `python -m pip install playwright`, run `python -m playwright install chromium` then `python test.py`. Set CHROMIUM to use a local Chromium executable.

Issues and pull requests welcome. Include browser version, steps, expected and observed results. For audio reports, prefer reproducible synthetic examples. Do not post private lyrics or unreleased tracks.

MIT licensed. See LICENSE.
