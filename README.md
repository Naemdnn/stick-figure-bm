# stick-figure-bm

Skill Bahasa Melayu untuk menghasilkan reel explainer animasi stick-figure menggunakan Claude Animation Skills.

## Kandungan

- `SKILL.md` — arahan skill untuk VO Melayu, penyelarasan masa dengan faster-whisper bahasa `ms`, binaan reel, dan semakan lembaran kenalan.

## Keperluan

Skill ini menggunakan enjin [Claude Animation Skills](https://github.com/artemnovitckii/claude-animation-skills). Klon enjin itu ke `~/claude-animation-skills` dan sediakan alat VO dengan:

```bash
bash ~/claude-animation-skills/kit/setup.sh --voice
```

Penyelarasan Bahasa Melayu menggunakan `kit/bm.sh` dan memerlukan sokongan `faster-whisper` bahasa `ms`.

## Pasang skill

Untuk Codex:

```bash
mkdir -p ~/.codex/skills/stick-figure-bm
cp SKILL.md ~/.codex/skills/stick-figure-bm/SKILL.md
```

Untuk Claude Code:

```bash
mkdir -p ~/.claude/skills/stick-figure-bm
cp SKILL.md ~/.claude/skills/stick-figure-bm/SKILL.md
```

Selepas dipasang, panggil sebagai `$stick-figure-bm` dalam Codex atau `/stick-figure-bm` dalam Claude Code.
