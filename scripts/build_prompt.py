#!/usr/bin/env python3
"""Build prompts/learning-artifact.md from the canonical SKILL.md body.

The skill/prompt pair was previously two hand-synchronized copies and
drifted by construction risk. Now: SKILL.md is the only source. Run:

    python3 scripts/build_prompt.py           # regenerate the prompt
    python3 scripts/build_prompt.py --check   # exit 1 if prompt is stale

The plain-chat prompt = wrapper + SKILL body (frontmatter stripped, the
harness-canon parenthetical removed). No third-party dependencies.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / ".agents" / "skills" / "learning-artifact" / "SKILL.md"
PROMPT = ROOT / "prompts" / "learning-artifact.md"

WRAPPER = """# learning-artifact — plain-chat prompt (GENERATED — do not edit)

Paste everything below the divider as your first message in a chat with no
file access, and end your message with your goal:

SEED: <what you want to learn>

One topic per chat. To resume in a fresh chat, do NOT repaste this prompt:
paste your saved STATE block ("learning-<topic>-state.txt") plus today's
date instead — see the resume addendum in README.md.

---
"""


def build() -> str:
    text = SKILL.read_text(encoding="utf-8")
    # Strip YAML frontmatter (first --- ... --- block).
    body = re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S)
    # The harness-canon parenthetical only makes sense inside the repo.
    body, n = re.subn(r" \(Harness canon:.*?hand\.\)", "", body, count=1, flags=re.S)
    assert n == 1, "harness-canon parenthetical not found; update build_prompt.py"
    return WRAPPER + body.lstrip("\n")


def main() -> int:
    generated = build()
    if "--check" in sys.argv:
        current = PROMPT.read_text(encoding="utf-8") if PROMPT.exists() else ""
        if current != generated:
            print("STALE: prompts/learning-artifact.md is not generated from SKILL.md", file=sys.stderr)
            print("Run: python3 scripts/build_prompt.py", file=sys.stderr)
            return 1
        print("ok: prompt is in sync with SKILL.md")
        return 0
    PROMPT.write_text(generated, encoding="utf-8")
    print(f"wrote {PROMPT.relative_to(ROOT)} ({len(generated.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
