import json, pathlib

flow = json.loads(pathlib.Path("challenges/challenge-1/Challenge_1.json").read_text())
readme = pathlib.Path("challenges/challenge-1/README.md").read_text()

tabs = [n for n in flow if n["type"] == "tab"]
nodes = [n for n in flow if n["type"] not in ("tab", "comment")]

lines = [readme, "", "## Flow summary", ""]
lines.append(f"- Tabs: {len(tabs)}")
lines.append(f"- Nodes: {len(nodes)}")
lines.append("")
lines.append("| Node | Type | Name |")
lines.append("|------|------|------|")
for n in nodes:
    lines.append(f"| `{n['id']}` | {n['type']} | {n.get('name', '')} |")

lines += ["", "## Flow JSON", "", "```json", json.dumps(flow, indent=2), "```"]
pathlib.Path("docs/challenge-1.md").write_text("\n".join(lines))
