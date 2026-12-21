import glob, re, subprocess, os
os.environ["TZ"] = "Asia/Kolkata"
PATTERN = re.compile(r'(<span class="stamp">)[^<]*(</span>)')
changed = False
for path in sorted(glob.glob("*.html")):
    date = subprocess.run(
        ["git", "log", "-1", "--format=%cd", "--date=format-local:%-d %B %Y",
         "--invert-grep", "--grep=Stamp last updated dates", "--", path],
        capture_output=True, text=True, check=True).stdout.strip()
    if not date:
        continue
    text = open(path, encoding="utf-8").read()
    new = PATTERN.sub(lambda m: m.group(1) + date + m.group(2), text)
    if new != text:
        open(path, "w", encoding="utf-8").write(new)
        changed = True
        print("stamped", path, date)
print("changed" if changed else "unchanged")
