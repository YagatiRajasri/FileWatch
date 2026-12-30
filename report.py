import re
from collections import Counter

events = []
try:
    with open("filewatch.log") as f:
        for line in f:
            m = re.match(r"(.+?) - \w+ - (CHANGED|NEW FILE|DELETED|ERROR)[: ]*(.*)", line.strip())
            if m:
                events.append((m.group(1), m.group(2), m.group(3)))
except FileNotFoundError:
    print("filewatch.log not found. Run monitor.py first.")

counts = Counter(e[1] for e in events)
rows = "".join(f"<tr><td>{t}</td><td>{k}</td><td>{p}</td></tr>" for t, k, p in events[::-1])
bars = "".join(f"<p>{k}: {'█' * v} ({v})</p>" for k, v in counts.items())

html = f"""<html><head><title>FileWatch Dashboard</title></head>
<body style="font-family:Arial;margin:40px">
<h1>FileWatch Dashboard</h1>
<h2>Counts by Type</h2>{bars or '<p>No events yet</p>'}
<h2>Recent Changes</h2>
<table border="1" cellpadding="8" cellspacing="0">
<tr><th>Time</th><th>Type</th><th>File</th></tr>{rows}</table>
</body></html>"""

with open("dashboard.html", "w") as f:
    f.write(html)

with open("report.md", "w") as f:
    f.write("# FileWatch Integrity Report\n\n")
    for k, v in counts.items():
        f.write(f"- {k}: {v}\n")
    f.write("\n## Events\n")
    for t, k, p in events:
        f.write(f"- {t} | {k} | {p}\n")

print(f"Done. {len(events)} events. Open dashboard.html")