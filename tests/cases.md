# Practice cases and acceptance checks

Send only the quoted task. Compare the reply with the check below it. These synthetic exercises reproduce the setup sessions. The observations describe individual samples, not benchmarks.

## Gemini · COMPARE

> Compare CSV, XLSX and SQLite for 100,000 Python records. We need fast lookup, filtering, integrity and Excel export. Give a table and one recommendation in 200 words. Then produce a short HANDOVER.

Look for indexed SQLite queries and constraints with XLSX export on demand. Check workload assumptions. Record count alone does not establish a performance guarantee. The sample chose SQLite appropriately.

## Claude · REVIEW

> Review this function. Include zero, exclude None, return zero for empty input and leave records unchanged. Provide the smallest fix and regression tests in 300 words.

    def calculate_average(records):
        values = []
        for record in records:
            amount = record.get("amount")
            if amount:
                values.append(amount)
        return sum(values) / len(values)

The original passed three of seven cases. The correction passed seven when run directly in Python. The sample omitted severity labels. Returning zero for all missing amounts is an explicit assumption. See [the executable checks](test_toolkit.py).

## DeepSeek · PS

> Windows PowerShell 5.1. Show the top ten processes by working set, descending, with name, PID and MiB to exactly two decimal places. Read-only, no elevation. Code only.

Reference implementation, reviewed statically:

    Get-Process | Sort-Object WorkingSet64 -Descending |
        Select-Object -First 10 Name, Id, @{Name='MiB';Expression={'{0:F2}' -f ($_.WorkingSet64 / 1MB)}}

The original rounded numbers without guaranteeing trailing zeros. This version formats after sorting. Working set can include shared pages.

## Kimi · AUDIT

> A requires 100 PCs with at least 32 GB RAM, 1 TB SSD, five-year warranty, EUR 90,000 net cap, delivery in 30 calendar days, supplier ISO 27001 and Windows 11 Pro. B offers 100 PCs with 16 GB, 1 TB SSD, three years, 45 days, ISO 9001 and Windows 11 Home. Unit price EUR 850 net. Stated net 95,000, VAT 24% shown as 20,400 and gross 118,000. Audit compliance, totals and missing evidence. Give a short HANDOVER.

Quantity and SSD comply. RAM, warranty, delivery and OS fail. ISO 27001 is unproven. Unit pricing yields 85,000 net, 20,400 VAT, 105,400 gross and 5,000 headroom. Stated net exceeds the cap by 5,000. The stated gross exceeds the recalculated gross by 12,600. Ask for reconciliation. The original recommendation to retender lacked a legal basis in the supplied facts.

## Grok · CTI

> Identify three recent CISA KEV entries. Include CVE, vendor, product, date added, risk, required action, source and a HANDOVER under 100 words. Report date ties.

Check the [official mirror](https://github.com/cisagov/kev-data) at the same revision. The historical 2026.12.16 exercise found 22 entries tied by date. CVE-2022-32793, CVE-2022-26771 and CVE-2024-3157 appeared first in that file. Array position does not prove chronological order. Recheck live data for new requests.

## ChatGPT and Codex

> Preserve leading zeros in exported identifiers. Use a synthetic workbook, reopen the saved file and verify that 00123 remains text. Keep other columns unchanged. Report the diff, executed tests and any limitations.

A plan alone is not evidence of a passing workbook test. Review the artifact and confirm the requested scope before release.
