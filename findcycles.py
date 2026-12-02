import re, pathlib, collections

names = collections.defaultdict(list)
base = {}
for p in pathlib.Path(".").rglob("*"):
    if p.suffix not in (".gd", ".cs") or any(x in p.parts for x in (".godot", "bin", "obj", ".git")):
        continue
    t = p.read_text(errors="ignore")
    if p.suffix == ".gd":
        cn = re.search(r'^\s*class_name\s+(\w+)', t, re.M)
        ex = re.search(r'^\s*extends\s+(\w+)', t, re.M)
        if cn:
            names[cn.group(1)].append(str(p))
            if ex: base[cn.group(1)] = ex.group(1)
    else:
        for m in re.finditer(r'(?:partial\s+)?class\s+(\w+)\s*:\s*([\w.]+)', t):
            names[m.group(1)].append(str(p))
            base[m.group(1)] = m.group(2).split(".")[-1]

print("Duplicate names:")
for n, ps in names.items():
    if len(ps) > 1: print(" ", n, ps)

print("Cycles:")
for s in base:
    seen, cur = [], s
    while cur in base and cur not in seen:
        seen.append(cur); cur = base[cur]
    if cur in seen:
        print(" ", " -> ".join(seen[seen.index(cur):] + [cur])); break
