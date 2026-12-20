
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

CSV_FILE = "students.csv"
THRESHOLD = 60

rows = [
    (1, "Aarav", "CSE", 78, "Pass"), (2, "Diya", "ECE", 55, "Pass"),
    (3, "Kabir", "CSE", 91, "Pass"), (4, "Meera", "MECH", 38, "Fail"),
    (5, "Rohit", "ECE", 66, "Pass"), (6, "Sana", "MECH", 72, "Pass"),
    (7, "Tara", "CSE", 45, "Pass"), (8, "Uday", "ECE", 83, "Pass"),
    (9, "Vani", "MECH", 59, "Pass"), (10, "Yash", "CSE", 34, "Fail"),
    (11, "Zoya", "ECE", 88, "Pass"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(rows)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        return [{**r, "ID": int(r["ID"]), "Score": float(r["Score"])} for r in csv.DictReader(f)]


def summarize(data):
    scores = [r["Score"] for r in data]
    print(f"Count={len(scores)}  Mean={sum(scores) / len(scores):.2f}  Min={min(scores)}  Max={max(scores)}")
    groups = defaultdict(list)
    for r in data:
        groups[r["Branch"]].append(r["Score"])
    print("Per-branch summary:")
    for b, s in sorted(groups.items()):
        print(f"  {b:<6} count={len(s)} mean={sum(s) / len(s):.2f}")


def export_json(data):
    with open("output.json", "w") as f:
        json.dump(data, f, indent=4)

def export_xml(data):
    root = ET.Element("students")
    for r in data:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for k in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, k.lower()).text = str(r[k])
    ET.indent(ET.ElementTree(root))
    ET.ElementTree(root).write("output.xml", encoding="utf-8", xml_declaration=True)


def export_html(data):
    head = "".join(f"<th>{h}</th>" for h in data[0])
    body = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in r.values()) + "</tr>" for r in data)
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body{{font-family:Arial;margin:30px}} table{{border-collapse:collapse;width:70%}}
th{{background:#2c3e50;color:#fff;padding:8px}} td{{border:1px solid #ccc;padding:8px;text-align:center}}
tr:nth-child(even){{background:#f2f2f2}}
</style></head><body><h2>Students scoring >= {THRESHOLD}</h2>
<table><tr>{head}</tr>{body}</table></body></html>"""
    with open("output.html", "w") as f:
        f.write(html)
def main():
    create_csv()
    data = read_csv()
    summarize(data)
    filtered = [r for r in data if r["Score"] >= THRESHOLD]
    print(f"\nRecords with Score >= {THRESHOLD}: {len(filtered)}")
    export_json(filtered)
    export_xml(filtered)
    export_html(filtered)
    print("Exported: output.json, output.xml, output.html")
if __name__ == "__main__":
    main()
