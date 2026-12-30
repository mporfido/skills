---
name: yt2raw
description: Scarica il transcript di un video YouTube e lo salva come fonte grezza in raw/. Da invocare esplicitamente.
disable-model-invocation: true
---

Lo script è impacchettato nella skill. Eseguilo sul URL fornito dall'utente, dalla
radice del progetto:

    python .claude/skills/yt2raw/yt2raw.py <URL> [--lang it,en] [--out raw]

- `--lang`: lingue sottotitoli in ordine di preferenza (default `it,en`).
- `--out`: cartella di destinazione (default `raw`, relativa alla radice del progetto).

Richiede `yt-dlp` nel PATH. Riprova da solo sugli errori 429 di YouTube. Il file
prodotto è una fonte GREZZA: l'ingest nella wiki (`wiki/fonti/…`) è un passo separato
descritto in CLAUDE.md.
