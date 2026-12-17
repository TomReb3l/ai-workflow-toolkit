# Setup and daily use

These profiles are optional. Start with one task and skip services you do not need. Menu labels may change. If a setting is missing, paste the relevant profile into a fresh conversation with the first task.

## ChatGPT Plus

1. Save a copy of existing preferences. In Settings → Personalization, merge [the general instructions](../profiles/ChatGPT-Instructions.txt) with your own preferences.
2. Keep one Project per ongoing application. Project instructions take priority in that project. Include relevant engineering rules from [AGENTS.md](../AGENTS.md), the target runtime, constraints and acceptance criteria.
3. Keep a single [project state](../templates/PROJECT_STATE.md) at meaningful milestones. Use the actual source and executed tests to resolve stale notes.
4. Check Settings → Usage and the reset times shown for your account. Shared five-hour and weekly allowances reset independently. Codex does not give Plus users a second independent allowance. API billing is separate. Check credit settings before continuing after a limit.

Use a fast option for straightforward transformations. Increase reasoning for consequential design decisions or complex debugging. Skip duplicate searches, repeated uploads, extra agents and full audits on unrelated changes. Recheck evidence when inputs change.

## Codex on Windows

Use a normal PowerShell session. If Codex is absent, install it with WinGet and reopen PowerShell.

    winget install --id OpenAI.Codex --exact --source winget
    codex --version
    codex login
    codex login status

Choose Sign in with ChatGPT for subscription access. To use the engineering instructions across repositories, run this optional block from the extracted toolkit root. It refuses to overwrite an existing global file.

    $homeDir = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
    New-Item -ItemType Directory -Force -Path $homeDir | Out-Null
    $src = (Resolve-Path -LiteralPath '.\AGENTS.md').Path
    $dst = Join-Path $homeDir 'AGENTS.md'
    if (Test-Path (Join-Path $homeDir 'AGENTS.override.md')) { throw 'Review the existing override first.' }
    [IO.File]::Copy($src, $dst, $false)
    if ((Get-FileHash $src).Hash -ne (Get-FileHash $dst).Hash) { throw 'Copy mismatch' }

If you already have instructions, merge them manually. Check nested instructions in the project. Open PowerShell in the target repository and run codex. Inspect /status, /model and /permissions. Start read-only for review. Allow workspace writes only for agreed edits. Keep approval prompts for changes outside scope. Avoid full access. Read-only mode still allows reading accessible secrets. Work from a sanitized copy.

Before changes, inspect git status --short and preserve uncommitted work. After changes, inspect git diff and git status --short, including new files. Run relevant tests. Ask before publishing, force updates or destructive operations. The example instructions do not enforce sandbox or Git policy.

## Five optional assistants

| Assistant | Where to put the profile | First use |
| --- | --- | --- |
| Gemini | Create a Skill or Gem named research-productivity-assistant. Describe it as research, comparison and translation support. Paste the profile into Instructions. | Select the skill and try COMPARE. |
| Claude | Create a Project named Senior Software Quality Engineer. Use Instructions for the profile. | Start a review chat inside the project. |
| DeepSeek | Paste the profile in a dedicated Programming and Automation chat. | Reapply in new chats if needed. |
| Kimi | Personalization → Chat settings → Instructions for Kimi. Back up existing preferences first. | Under Saved Prompts add the six files in [kimi](../kimi), using each filename without .txt as the trigger and its contents as the prompt. |
| Grok | Keep the default style and paste the profile into customization instructions. Save and open a new chat. | Try CTI with public information. |

The labels QUICK, CTI and HANDOVER are prompt conventions. They cannot change billing, model selection or scheduling. A chat confirmation is not proof of persistent configuration.

## Handover

Use [the template](../templates/HANDOVER.txt) only for an unresolved task. Review the summary for secrets and unsupported claims. Copy it to the next service with a specific next action. No accounts are linked by the toolkit.

## References

[Plus and limits](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus) · [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [CLI](https://developers.openai.com/codex/cli/) · [Instruction discovery](https://developers.openai.com/codex/guides/agents-md/) · [Usage](https://chatgpt.com/codex/settings/usage)
