#!/usr/bin/env python3
"""Flag common AI-writing patterns. Usage: check.py FILE  (or pipe text in).
Exit code 1 if anything is flagged. Flags are prompts to reread, not verdicts."""
import re, sys

RULES = {
    "leftover (remove)": r"oaicite|contentReference|oai_citation|turn\d+(search|image|news|file)\d+|\[cite: ?[\d, ]+\]|grok[_-](card|render)|attached_file|【\d+†|:::writing|\d{4}-XX-XX|PASTE_\w+|\[(Your|Insert|Describe)[^\]]*\]",
    "chat talk": r"\b(I hope this (helps|message finds you)|Certainly!|Of course!|Great question|You're absolutely right|Let me know if|Would you like|as of my last|knowledge (update|cutoff))",
    "inflated": r"\b((stands|serves) as|testament|pivotal|crucial|vital role|key (role|moment|turning point)|indelible|deeply rooted|evolving landscape|setting the stage|enduring)\b",
    "brochure": r"\b(nestled|in the heart of|vibrant|breathtaking|renowned|groundbreaking|boasts|rich (history|heritage|tapestry)|diverse (array|range)|seamless(ly)?|commitment to)\b",
    "AI vocabulary": r"\b(additionally|delv\w+|foster\w*|garner\w*|showcas\w+|underscor\w+|interplay|intrica\w+|meticulous\w*|bolster\w*|tapestry|align(s|ed|ing)? with|robust|leverag\w+)\b",
    "-ing tail": r",\s+(highlighting|underscoring|emphasi[sz]ing|reflecting|symboli[sz]ing|ensuring|contributing|fostering|showcasing|cementing|solidifying)\b",
    "negative parallel": r"\bnot (just|only|merely)\b[^.!?]{0,80}\b(but|it'?s)\b|\b(it|this|that)('s| is| isn't|’s| isn’t) not\b[^.!?]{0,60}[,;—]\s*(it|but)",
    "vague source": r"\b(experts|observers|critics|researchers|many) (say|argue|note|believe|have (cited|noted))|industry reports|widely (regarded|considered)",
    "formula ending": r"\b(despite (these|its) \w*|in (conclusion|summary)|future outlook|overall,)",
    "emoji": r"[\U0001F300-\U0001FAFF\u2705\u2728\u274C]",
    "bold label list": r"^\s*([-*•]|\d+\.)\s+\*\*[^*]+(:\*\*|\*\*:)",
}

def check(text):
    text = text.replace("’", "'")
    # blank out code, keeping line numbers
    text = re.sub(r"```.*?```", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for name, rx in RULES.items():
            for m in re.finditer(rx, line, re.I):
                hits.append((n, name, m[0].strip()))
        h = re.match(r"#+\s+(.*)", line)
        if h:
            w = [x for x in h[1].split()[1:] if len(x) > 3 and x.isalpha()]
            if len(w) >= 2 and all(x[0].isupper() for x in w):
                hits.append((n, "title-case heading?", h[1]))
    words = max(len(text.split()), 1)
    for label, count, limit in (("em dashes", text.count("—"), 3), ("bold spans", len(re.findall(r"\*\*[^*\n]+\*\*", text)), 5)):
        if count and count * 1000 / words > limit and count > 1:
            hits.append((0, f"many {label}", f"{count} in {words} words"))
    return hits

if __name__ == "__main__":
    src = open(sys.argv[1], encoding="utf-8") if len(sys.argv) > 1 else sys.stdin
    hits = check(src.read())
    for n, name, found in hits:
        print(f"{'line ' + str(n) if n else 'whole text'}: {name}: {found}")
    print(f"{len(hits)} flag(s)")
    sys.exit(1 if hits else 0)
