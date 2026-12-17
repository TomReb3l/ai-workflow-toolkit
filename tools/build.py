"""Generate a standalone local launcher from the reviewed text files."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
TOOLS = [
    ('ChatGPT', 'Project decisions', 'https://chatgpt.com/', 'Compare two migration strategies. Include risks, cost assumptions and a rollback plan.'),
    ('Codex', 'Local development', '', 'Preserve leading zeros in Excel exports. Test 00123 by reopening the workbook. Report the diff.'),
    ('Gemini', 'Research and comparisons', 'https://gemini.google.com/', 'COMPARE CSV, XLSX and SQLite for 100,000 Python records with fast filtering and Excel export.'),
    ('Claude', 'Software review', 'https://claude.ai/', 'REVIEW price = supplied_price or 10 when zero is valid and only None means missing.'),
    ('DeepSeek', 'Scripts and SQL', 'https://chat.deepseek.com/', 'PS Show the top 10 processes by working set in MiB to exactly two decimals. PowerShell 5.1, read-only.'),
    ('Kimi', 'Documents and data', 'https://www.kimi.com/', 'Audit 100 units at EUR 850 net each against a stated net total of EUR 95,000. Budget EUR 90,000.'),
    ('Grok', 'Public sources and advisories', 'https://grok.com/', 'CTI Check three recent CISA KEV entries. Include official sources and explain date ties.'),
]


def generate():
    data = {}
    for name, role, url, example in TOOLS:
        path = ROOT / 'profiles' / (name + '.txt')
        if name == 'ChatGPT':
            path = ROOT / 'profiles/ChatGPT-Instructions.txt'
        elif name == 'Codex':
            path = ROOT / 'AGENTS.md'
        data[name] = dict(role=role, url=url, example=example, profile=path.read_text(encoding='utf8'))
    prompts = {p.stem: p.read_text(encoding='utf8') for p in sorted((ROOT / 'kimi').glob('*.txt'))}
    payload = json.dumps([data, prompts]).replace('<', r'\u003c')
    return (ROOT / 'tools/template.html').read_text(encoding='utf8').replace('/*DATA*/', payload)


if __name__ == '__main__':
    (ROOT / 'START.html').write_bytes(generate().encode())
