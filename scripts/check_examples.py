from pathlib import Path
import re, subprocess, sys, html
count = 0
for p in Path("docs").rglob("*.md"):
    s = p.read_text(encoding="utf-8")
    for code, expected in re.findall(r'```python\n# DPE_EXEC\n(.*?)\n```\s*<div class="dpe"><div class="codebox"><div class="consolehead">SORTIE ATTENDUE · VÉRIFIÉE PAR CI</div><pre>(.*?)</pre>', s, re.S):
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=30, check=True)
        assert result.stdout.strip() == html.unescape(expected).strip(), (p, result.stdout, expected)
        count += 1
assert count >= 9, count
print(f"{count} exemples Python exécutés et comparés")
