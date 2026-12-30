#!/usr/bin/env python3
"""
yt2raw.py — scarica il transcript di un video YouTube e lo scrive come fonte in raw/.

Uso:
    python .claude/skills/yt2raw/yt2raw.py <URL> [--lang it,en] [--out raw]

Richiede: yt-dlp nel PATH. Nessuna dipendenza Python esterna.

Cosa fa:
  1. Estrae i metadati (titolo, canale, data, id) con `yt-dlp --dump-single-json`.
  2. Scarica i sottotitoli (prima quelli manuali, poi gli auto-generati).
  3. Pulisce il .vtt: via timestamp, tag e righe duplicate → prosa leggibile.
  4. Scrive raw/<slug>.md con un header minimale + il transcript.

Il file resta una fonte GREZZA: l'ingest nella wiki (wiki/fonti/...) è un passo separato.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from datetime import date
from pathlib import Path


def _run_once(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")


def run(cmd, retries=3):
    """Come subprocess.run, ma riprova sugli errori 429 (Too Many Requests) di YouTube."""
    backoff = [5, 15, 45]
    for attempt in range(retries + 1):
        res = _run_once(cmd)
        if res.returncode == 0:
            return res
        rate_limited = re.search(r"\b429\b|too many requests", res.stderr or "", re.I)
        if rate_limited and attempt < retries:
            wait = backoff[min(attempt, len(backoff) - 1)]
            print(f"Rate limited (429), retry tra {wait}s…", file=sys.stderr)
            time.sleep(wait)
            continue
        return res
    return res


def slugify(text):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    return re.sub(r"-+", "-", text).strip("-")[:70]


def clean_vtt(vtt_text):
    """VTT (anche auto-generato) → prosa pulita."""
    lines = []
    for line in vtt_text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s in ("WEBVTT",) or s.startswith(("Kind:", "Language:", "NOTE")):
            continue
        if "-->" in s:  # riga di timing
            continue
        if s.isdigit():  # numero di cue
            continue
        s = re.sub(r"<[^>]+>", "", s)            # tag <c>, <00:00:01.500>, ecc.
        s = re.sub(r"\s+", " ", s).strip()
        if s:
            lines.append(s)
    # dedup di righe consecutive uguali (tipico delle caption a scorrimento)
    out = []
    for l in lines:
        if not out or out[-1] != l:
            out.append(l)
    # ricompone in un blocco di testo, spezzando in paragrafi ogni ~40 righe
    paras, buf = [], []
    for l in out:
        buf.append(l)
        if len(buf) >= 40:
            paras.append(" ".join(buf))
            buf = []
    if buf:
        paras.append(" ".join(buf))
    return "\n\n".join(paras)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--lang", default="it,en", help="lingue sottotitoli, in ordine di preferenza")
    ap.add_argument("--out", default="raw", help="cartella di destinazione")
    args = ap.parse_args()

    # 1. metadati
    meta = run(["yt-dlp", "--dump-single-json", "--skip-download", args.url])
    if meta.returncode != 0:
        sys.exit(f"yt-dlp (metadati) fallito:\n{meta.stderr}")
    info = json.loads(meta.stdout)
    title = info.get("title", "senza-titolo")
    channel = info.get("uploader") or info.get("channel", "?")
    upload = info.get("upload_date")  # YYYYMMDD
    upload_fmt = f"{upload[:4]}-{upload[4:6]}-{upload[6:]}" if upload else "?"
    vid = info.get("id", "")

    with tempfile.TemporaryDirectory() as tmp:
        tmpl = str(Path(tmp) / "sub")
        # 2. scarica sottotitoli (manuali + auto), formato vtt
        sub = run([
            "yt-dlp", "--skip-download",
            "--write-subs", "--write-auto-subs",
            "--sub-langs", args.lang,
            "--sub-format", "vtt",
            "-o", tmpl, args.url,
        ])
        vtts = list(Path(tmp).glob("*.vtt"))
        if not vtts:
            sys.exit(f"Nessun sottotitolo trovato per lingue '{args.lang}'.\n{sub.stderr}")
        # preferisci un file NON auto (di solito senza il suffisso lingua .auto)
        vtts.sort(key=lambda p: (".auto." in p.name or "-auto" in p.name, len(p.name)))
        transcript = clean_vtt(vtts[0].read_text(encoding="utf-8", errors="ignore"))

    slug = slugify(title)
    year = upload[:4] if upload else ""
    fname = f"{slug}-{year}.md" if year else f"{slug}.md"
    out_path = Path(args.out) / fname
    out_path.parent.mkdir(parents=True, exist_ok=True)

    header = (
        f"# {title}\n\n"
        f"**Tipo:** trascrizione video (YouTube)\n"
        f"**Canale:** {channel}\n"
        f"**Data video:** {upload_fmt}\n"
        f"**URL:** https://www.youtube.com/watch?v={vid}\n"
        f"**Scaricato:** {date.today().isoformat()} con yt-dlp\n\n"
        f"---\n\n"
    )
    out_path.write_text(header + transcript + "\n", encoding="utf-8")
    words = len(transcript.split())
    print(f"OK  {out_path}  ({words} parole)")


if __name__ == "__main__":
    main()
