
import random
from collections import Counter
from datetime import datetime, timedelta

LOG, REPORT, AUDIT = "server.log", "report.txt", "audit.txt"
def generate_log(n=30):
    random.seed(42)
    msgs = {
        "INFO": ["User login successful", "Request served in 120ms", "Cache refreshed", "Backup completed"],
        "WARNING": ["Disk usage above 80 percent", "Slow response detected", "Retrying database connection"],
        "ERROR": ["Database connection failed", "Timeout while calling payment service", "Null pointer in handler"],
    }
    t = datetime(2026, 12, 1, 9, 0, 0)
    with open(LOG, "w") as f:                     
        for _ in range(n):
            t += timedelta(minutes=random.randint(1, 15))
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(msgs[level])}\n")
def analyze():
    lines = words = chars = 0
    levels = Counter()
    freq = Counter()
    with open(LOG, "r") as f:                     
        for line in f:
            lines += 1
            chars += len(line)
            tokens = line.split()
            words += len(tokens)
            levels[tokens[2]] += 1
            freq.update(w.lower() for w in tokens[3:])    
    return lines, words, chars, levels, freq.most_common(5)
def main():
    generate_log()
    lines, words, chars, levels, top5 = analyze()
    with open(REPORT, "w") as r:
        r.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 32 + "\n")
        r.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
        r.write("Severity counts:\n")
        for lv in ("INFO", "WARNING", "ERROR"):
            r.write(f"  {lv:<8}: {levels[lv]}\n")
        r.write("\nTop 5 most frequent words:\n")
        for w, c in top5:
            r.write(f"  {w:<12}: {c}\n")
    with open(AUDIT, "a") as a:                    
        a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    print(open(REPORT).read())
    print("Files created:", LOG, REPORT, AUDIT)

if __name__ == "__main__":
    main()
