"""Rebuild the three-page A4 field guide with ReportLab."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit

out = Path(__file__).resolve().parents[1] / "docs/field-guide.pdf"
c = Canvas(str(out), pagesize=(595,842), invariant=1)
c.setTitle("ChatGPT Plus and five free AI assistants")
navy, teal = "#142f46", "#006c65"


def text(x,y,value,size=12,width=505,bold=False,color=navy):
    font = "Helvetica-Bold" if bold else "Helvetica"
    c.setFont(font,size)
    c.setFillColor(color)
    for line in simpleSplit(value,font,size,width):
        c.drawString(x,842-y,line)
        y += 1.36*size
    return y


def page(n,title,desc):
    text(42,48,"AI WORKFLOW TOOLKIT     /     CHATGPT PLUS",10,bold=True,color=teal)
    text(500,48,f"0{n} / 03",10,bold=True)
    text(42,94,title,26,bold=True)
    text(42,126,desc,13)
    text(42,805,"FIELD GUIDE     /     ENGLISH EDITION                                         17 DEC 2026",10,bold=True,color=teal)


def card(y,h,title,body):
    c.setFillColor("#eaf5f3")
    c.roundRect(42,842-y-h,511,h,9,stroke=0,fill=1)
    text(58,y+23,title,13,bold=True,color=teal)
    if text(58,y+44,body,11.7,477)>y+h+5:
        raise ValueError(title)


page(1,"Which assistant should I open?","Start with one tool. Bring in a second only when a specific question remains. These roles are suggestions, and free plan features can change.")
rows = [
    ("ChatGPT Plus","Architecture, trade-offs and project decisions. Ask for a recommendation with assumptions, costs, risks and acceptance criteria."),
    ("Codex CLI","Local changes, debugging and testing. Ask for the smallest patch, a diff and evidence from relevant tests."),
    ("Gemini","Everyday questions, translation and product research. Compare on equal terms and check dates, prices and primary sources."),
    ("Claude","Independent code review and technical writing. Request a reproducible example, impact, minimal correction and regression test."),
    ("DeepSeek","Small scripts, PowerShell, SQL and formulas. Specify runtime and shell, then check edge cases and side effects."),
    ("Kimi","Long documents, bids and requirements. Ask for page references, recalculated totals and clear gaps in evidence."),
    ("Grok","Public news and defensive advisories. Check the original announcement, dates and independent corroboration.")]
for i,(name,body) in enumerate(rows):
    card(170+i*77,72,name,body)
text(42,739,"When the stakes are high",13,bold=True,color=teal)
text(42,758,"Check a primary source or test on a copy before acting. Two assistants may repeat the same error from the same source.",11.5)
c.showPage()
page(2,"Get more from your Plus plan","Use the plan you already have. Check the limits shown in your account before starting a large job.")
card(170,110,"01   Check both time windows","Open Settings > Usage. Check the five-hour and weekly windows. A short reset does not renew the weekly allowance. In Codex CLI, use /status. Codex shares usage with Plus. Check separate feature notices for their own reset times.")
card(292,110,"02   Keep one project per application","Project instructions take priority inside the project. Include relevant general rules, the runtime and what counts as success. Keep only the current working copy and a short record of the verified version, decisions and pending work.")
card(414,110,"03   Match effort to risk","State the goal, environment, constraints and output in one request. Choose a fast option for simple transformations. Spend more reasoning on complex failures or database changes. Repeat checks only when the evidence has changed.")
card(536,110,"04   Review permissions before editing","Open PowerShell in your repository and run codex. Check /permissions. Start read-only for a review. For edits, limit writes to the project. Preserve existing work and inspect the diff. Keep secrets outside the accessible working copy.")
text(42,679,"Avoid surprise charges",13,bold=True,color=teal)
text(42,700,"Sign in with ChatGPT for subscription access. API use is billed separately. Check credit settings before continuing after a limit. Wait for renewal if you want to avoid extra purchases.",11.5)
for x,name,url in [(42,"Plus limits","https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus"),(160,"Projects","https://help.openai.com/en/articles/10169521-projects-in-chatgpt"),(275,"Codex CLI","https://developers.openai.com/codex/cli/"),(402,"Usage dashboard","https://chatgpt.com/codex/settings/usage")]:
    text(x,765,name,11,bold=True,color=teal)
    c.linkURL(url,(x,73,x+102,90))
c.showPage()
page(3,"From request to verified result","Copy the nearest example, change the details and check the output. Stop once the acceptance criteria are met.")
card(170,108,"DeepSeek   /   Windows process report","In Windows PowerShell 5.1, list the ten processes with the largest WorkingSet64. Show name, PID and MiB with exactly two decimal places. Sort numerically before formatting. Read-only, no elevation, code only.")
card(292,108,"Kimi   /   Bid review","Compare both attachments. For each requirement cite the page and supporting evidence. Separate confirmed deviations from missing evidence. Show the submitted total and your recalculation side by side.")
card(414,108,"Codex   /   Excel export","Fix the export that strips leading zeros from identifiers. Preserve all other columns and my existing changes. Reopen the output file and check that 00123 remains text. Report the changes and tests you ran.")
card(536,108,"HANDOVER   /   Transfer a task","In 100 words or fewer, state the goal, verified findings, sources or executed tests, open questions and one next action. Remove personal data and secrets. Distinguish proposed tests from completed tests.")
text(42,684,"Before sharing",14,bold=True,color=teal)
text(42,708,"Review the summary before pasting it into another service. Transfers are manual. Use public or synthetic inputs. Keep confidential documents, private code, raw logs, keys and credentials out of unapproved services.")
c.save()
