"""Rule-based hook ideas from caption text. Offline, no AI API needed."""

def hook_ideas(cues, limit=5):
    text=" ".join(c.text.replace("\n"," ") for c in cues).strip()
    if not text: return []
    first=" ".join(text.split()[:8])
    ideas=[
        f"Ruko! {first}...",
        f"Ye galti mat karna: {first}",
        f"Sach ye hai — {first}",
        f"Last tak dekho: {first}",
        f"Koi nahi batata: {first}",
    ]
    return ideas[:limit]
