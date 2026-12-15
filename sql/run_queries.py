"""Run every query in sql/queries.sql against data/credit_risk.db and write sql/results.md.
Run from the project root:  python sql/run_queries.py"""
import sqlite3, re
con = sqlite3.connect("data/credit_risk.db")
sql = open("sql/queries.sql").read()
blocks = [b.strip() for b in re.split(r"\n(?=-- Q\d+\.)", sql) if b.strip().startswith("-- Q")]
out = ["# SQL results (credit-risk capstone)\n"]
for b in blocks:
    title = b.splitlines()[0][3:]
    cur = con.execute(b)
    cols = [d[0] for d in cur.description]
    out.append(f"### {title}\n")
    out.append("| " + " | ".join(cols) + " |")
    out.append("|" + "---|" * len(cols))
    for r in cur.fetchall():
        out.append("| " + " | ".join("" if x is None else str(x) for x in r) + " |")
    out.append("")
open("sql/results.md", "w").write("\n".join(out))
print("\n".join(out))
