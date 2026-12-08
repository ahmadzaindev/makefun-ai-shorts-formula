"""Best AI Shorts Formula: Lock Hook, Caption and Retention.

A compact AI Shorts formula, at most 280 characters: hook template, caption system, retention beats and tool chain, applied beat by beat to the example Short. The program weighs candidates the way the brief does: a complete formula first, then an exact 0-2s hook lock, then concrete caption rules, then a beat map with re-hooks, then rerunnable tools and settings.
"""

import os

LIMIT = 280

CANDIDATES = ['Make a strong hook in the first seconds, add captions, keep it interesting, and post every day with the same style.', 'HOOK: open on the result, ask a question, answer it at the end. CAPTIONS: big words in the middle. RETENTION: change the visual every 3 seconds and end on a cliffhanger. TOOLS: any editor, vertical 9:16.', "HOOK 0-2s: 06:00 alarm, wallet up; 'AI farmed while I slept'; loop:how much? CAPS word×word bold white low-3rd, $/time yellow. BEATS: 2-8s 02:00/03:30/05:00; 8s 'then it broke'; 14-25 fix; 25-30 balance+tomorrow Q→0. TOOLS: AI-gen,CapCut, TTS1.0x, 1080x1920, beatcut. LOCK daily."]

# Concrete details the brief rewards, not moods.
SPECIFIC = ['0-2s', '06:00', 'word×word', 'low-3rd', '02:00/03:30/05:00', 'then it broke', '1080x1920', 'capcut', 'tts1.0x']
# Signals the line really closes the loop / lands the twist.
TRUE = ['loop', 'yellow', 'q→0', 'beatcut', 'lock daily']
# Generic filler the brief punishes.
BAD = ['keep it interesting', 'any editor', 'strong hook']


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) > LIMIT:
        points -= 1000
    points -= abs(len(text) - 150) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
