"""Check the emitted entry independently of the generator."""

from pathlib import Path
import re
from decimal import Decimal

text = Path("out/entry.txt").read_text(encoding="utf-8")
assert 1 <= len(text) <= 1000, len(text)
lower = text.lower()
for section, expected in (("Top", "1.20"), ("Heart", "2.60"), ("Base", "6.20")):
    match = re.search(rf"^{section} (\d+\.\d+): (.+)\.$", text, re.I | re.M)
    assert match, section
    weights = re.findall(r" (\d*\.\d+)(?=,|$)", match[2])
    assert sum(map(Decimal, weights)) == Decimal(expected), (section, weights)
assert sum(map(Decimal, ("1.20", "2.60", "6.20"))) == Decimal("10.00")
assert "20%" in text and "40g" in text and "50g" in text
assert re.search(r"macerat\w*[^\n]*4 weeks", lower)
assert "patch test" in lower and "24–48h" in text
print(f"PASS — {len(text)} characters")
print(text)
