with open("frontend/src/store/coursesStore.ts", encoding="utf-8") as f:
    content = f.read()
lines = content.split("\n")
course_lines = []
for line in lines:
    s = line.strip()
    if s.startswith("{id:") and ("slug:" in s) and ("rating:" in s):
        course_lines.append("  " + s)
print("Found courses:", len(course_lines))
for c in course_lines:
    print(c[:80])
