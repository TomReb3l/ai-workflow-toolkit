# AI Workflow Toolkit

Choose one assistant for a task, give it only the context it needs, and verify the result before you use it. This English kit pairs ChatGPT Plus and Codex with five optional free accounts. It uses manual copy and paste. No API keys, background agents or paid integrations are required.

**[Printable field guide](docs/field-guide.pdf)** · **[Setup](docs/setup.md)** · **[Practice cases](tests/cases.md)** · **[Project notes](templates/PROJECT_STATE.md)**

## Try it in two minutes

1. Download the repository with **Code → Download ZIP** and extract it. Open **START.html** locally in a browser. GitHub's file viewer shows the source.
2. Select a tool and try its example. Review the text, then copy the profile and task into a new conversation. If the profile is already saved, copy only the task.
3. Check one concrete result against the [practice cases](tests/cases.md). Use HANDOVER only if the next step needs another tool.

| Start here | Use it for | Check before accepting |
| --- | --- | --- |
| [ChatGPT Plus](profiles/ChatGPT-Instructions.txt) | Architecture and decisions across a project | Constraints, assumptions and trade-offs |
| [Codex](AGENTS.md) | Editing a working tree and running tests | Actual diff, permissions and test output |
| [Gemini](profiles/Gemini.txt) | Everyday research and comparisons | Primary sources, prices and dates |
| [Claude](profiles/Claude.txt) | Independent code review and documentation | Reproducible findings and regression tests |
| [DeepSeek](profiles/DeepSeek.txt) | Small scripts, formulas and SQL | Shell, versions, edge cases and side effects |
| [Kimi](profiles/Kimi.txt) | Long documents and structured extraction | Page references, arithmetic and missing evidence |
| [Grok](profiles/Grok.txt) | Public reporting and defensive advisories | Original publication, dates and corroboration |

These are suggested roles based on small exercises. They do not rank models or guarantee availability, savings or accuracy. The English profiles consolidate the original setup and later corrections. The exercises use synthetic or public data.

## Example workflow

An export turns 00123 into 123. Start in Codex with a synthetic workbook. Ask for the smallest change and a test that reopens the saved file. Inspect the diff. If the change touches shared formatting, send Claude only the sanitized function and the failing case. Stop once the export and unaffected columns are verified.

## Privacy and maintenance

The launcher builds text locally. Opening a provider link contacts that provider. Pasting content into its service may disclose it. Keep confidential files, personal records, credentials, internal logs and proprietary code out of unapproved services. Review copied text and clipboard history on shared devices.

Edit the files in profiles/ and kimi/, then run these commands from the repository root with Python 3.10+.

    python tools/build.py
    python -m unittest discover -s tests -v

The HTML build and tests need only Python. To regenerate the printable guide, install ReportLab in a virtual environment and run python tools/guide.py. Keep generated files in sync with their sources.
