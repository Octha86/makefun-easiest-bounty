"""One-word entry for The Easiest Bounty in the World.

Candidate comparison against the published judge rubric:
- incandescent: immediate heat, light and power, but comparatively familiar.
- bioluminescence: strange living light, though long and technical.
- cattywampus: funny sound and fresh, but its meaning is less immediate.
- noctilucent: night-shining; beautiful, uncommon, charged and standalone.

Pairwise, noctilucent beats incandescent on freshness and strangeness while
keeping the same charge of light; it beats bioluminescence on elegance and
brevity, and cattywampus on immediate emotional force. It also avoids the
visible field's repeated choices such as sonder, petrichor and apricity.
"""

from pathlib import Path

WORD = "noctilucent"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
