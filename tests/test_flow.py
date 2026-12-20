"""Functional test for Challenge 1: timestamp -> HH:mm:ss."""
import json
import pathlib
import re
import subprocess
import sys
import time

import requests

BASE = "http://localhost:1880"
FLOW_FILE = pathlib.Path("challenges/challenge-1/Challenge_1.json")
CONTAINER = "nodered"

flow = json.loads(FLOW_FILE.read_text())

# 1. Structure checks: the flow must contain the three node types we expect
types = {n["type"] for n in flow}
for expected in ("inject", "function", "debug"):
    assert expected in types, f"Flow has no '{expected}' node"

# 2. Test-time change only: make debug nodes write to the Node-RED log
for node in flow:
    if node["type"] == "debug":
        node["console"] = "true"
        node["active"] = True

r = requests.post(
    f"{BASE}/flows",
    json=flow,
    headers={"Node-RED-Deployment-Type": "full"},
    timeout=10,
)
assert r.status_code in (200, 204), f"Deploy failed: {r.status_code} {r.text}"
time.sleep(3)

# 3. Trigger every inject node through the Admin API
inject_ids = [n["id"] for n in flow if n["type"] == "inject"]
for node_id in inject_ids:
    r = requests.post(f"{BASE}/inject/{node_id}", timeout=10)
    assert r.status_code == 200, f"Inject {node_id} failed: {r.status_code}"
time.sleep(3)

# 4. Read the log and look at what the debug node printed
logs = subprocess.run(
    ["docker", "logs", CONTAINER], capture_output=True, text=True
).stdout
logs += subprocess.run(
    ["docker", "logs", CONTAINER], capture_output=True, text=True
).stderr

# Log lines look like: "20 Dec 12:34:56 - [info] [debug:name] 14:02:09"
# Strip the log's own timestamp prefix so we only see node output.
debug_output = []
for line in logs.splitlines():
    line = re.sub(r"^\d{1,2} \w{3} \d{2}:\d{2}:\d{2} - ", "", line)
    if "[debug" in line:
        debug_output.append(line.split("]", 2)[-1].strip())

print("Debug node output:", debug_output)
assert debug_output, "Debug node produced no output"

pattern = re.compile(r"\b([01]\d|2[0-3]):[0-5]\d:[0-5]\d\b")
assert any(pattern.search(o) for o in debug_output), (
    f"No HH:mm:ss value found in debug output: {debug_output}"
)

print("Flow test passed")
sys.exit(0)
