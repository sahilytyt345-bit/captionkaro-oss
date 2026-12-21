"""Minimal SRT parsing and cleaning (standard library only)."""
import re
from dataclasses import dataclass

TIME_RE = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")

@dataclass
class Cue:
    start: float
    end: float
    text: str

def _to_sec(h,m,s,ms): return int(h)*3600+int(m)*60+int(s)+int(ms)/1000
def _fmt(t):
    h=int(t//3600); m=int(t%3600//60); s=int(t%60); ms=int(round((t-int(t))*1000))
    if ms==1000: s+=1; ms=0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def parse_srt(content: str):
    cues=[]
    for block in re.split(r"\n\s*\n", content.strip()):
        lines=[l.strip() for l in block.splitlines() if l.strip()]
        if not lines: continue
        match=None; text_lines=[]
        for line in lines:
            found=TIME_RE.search(line)
            if found: match=found
            elif not line.isdigit(): text_lines.append(line)
        if match and text_lines:
            g=match.groups()
            cues.append(Cue(_to_sec(*g[:4]), _to_sec(*g[4:]), " ".join(text_lines)))
    return cues

def clean_cues(cues, max_chars=42):
    """Drop empty cues, fix overlaps, split very long lines."""
    cleaned=[]
    for cue in sorted(cues, key=lambda c:c.start):
        text=" ".join(cue.text.split())
        if not text or cue.end<=cue.start: continue
        if cleaned and cue.start < cleaned[-1].end:
            cue=Cue(cleaned[-1].end, max(cue.end, cleaned[-1].end+0.4), text)
        words=text.split(); lines=[]; current=""
        for w in words:
            if len(current)+len(w)+1>max_chars and current:
                lines.append(current); current=w
            else: current=(current+" "+w).strip()
        if current: lines.append(current)
        cleaned.append(Cue(cue.start, cue.end, "\n".join(lines)))
    return cleaned

def to_srt(cues):
    return "\n\n".join(f"{i}\n{_fmt(c.start)} --> {_fmt(c.end)}\n{c.text}" for i,c in enumerate(cues,1))+"\n"
