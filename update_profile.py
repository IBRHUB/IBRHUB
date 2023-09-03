import re
from datetime import date

START = date(2009, 1, 7)


def uptime():
    today = date.today()
    years = today.year - START.year
    months = today.month - START.month
    if today.day < START.day:
        months -= 1
    if months < 0:
        years -= 1
        months += 12
    return f"Uptime: {years} years, {months} months"


with open("README.md", encoding="utf-8") as f:
    text = f.read()

with open("ascii.txt", encoding="utf-8") as f:
    art = f.read().strip("\n")

block = f"<!-- card -->\n```text\n{art}\n\n{uptime()}\n```\n<!-- /card -->"
text = re.sub(r"<!-- card -->.*<!-- /card -->", lambda m: block, text, flags=re.S)

with open("README.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
