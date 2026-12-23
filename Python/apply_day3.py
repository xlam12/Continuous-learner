"""Run in the training root. No commits, remote access or dependencies."""
from pathlib import Path
import platform
import sys

source = '''"""Day 3 — devops-platform-inspector workload exercise."""

cluster = {"name": "prod-gke", "region": "us-west1", "environment": "production"}
expected_services = {"frontend", "backend", "database", "cache", "worker"}
# Service, desired replicas, ready replicas, CPU percentage
workloads = [
    ("frontend", 3, 3, 65),
    ("backend", 4, 2, 85),
    ("database", 2, 2, 90),
    ("cache", 2, 0, 45),
    ("monitoring", 1, 1, 70),
]
cpu_threshold = 80

# R1–R3
deployed_services = {workload[0] for workload in workloads}
missing_services = expected_services - deployed_services
unexpected_services = deployed_services - expected_services

# R4–R7
healthy_services = [
    name for name, desired, ready, _ in workloads if desired == ready
]
unhealthy_services = [
    name for name, desired, ready, _ in workloads if desired != ready
]
service_cpu_usage = {name: cpu for name, _, _, cpu in workloads}
high_cpu_services = {
    name: cpu for name, _, _, cpu in workloads if cpu >= cpu_threshold
}

# R8–R10
total_desired_replicas = 0
total_ready_replicas = 0
total_replica_shortage = 0

for _, desired, ready, _ in workloads:
    total_desired_replicas += desired
    total_ready_replicas += ready
    if desired > ready:
        total_replica_shortage += desired - ready
'''

if sys.version_info < (3, 12):
    sys.exit("Use Python 3.12 or newer.")
master = Path("PYTHON_TRAINING_MASTER.md")
if not master.is_file() or not Path("AGENTS.md").is_file() or master.is_symlink():
    sys.exit("Run in the training root with AGENTS.md and a regular master file.")
old = master.read_text()
folders = [p for p in Path.cwd().iterdir() if p.is_dir()
           and p.name.lower().replace("-", "").replace("_", "").replace(" ", "") in ("day3", "day03")]
if len(folders) > 1:
    sys.exit("Multiple Day 3 folders. Review manually.")
folder = folders[0] if folders else Path("Day-3")
target = folder / "workload_inspector.py"
if folder.is_symlink() or target.is_symlink() or (target.exists() and target.read_text() != source):
    sys.exit("Existing file differs or path is a symlink. No changes made.")

# Verify only the embedded exercise, never code from the repository.
inputs, body = source.split("# R1–R3")
state = {}
exec(inputs, state)
before = repr([state[k] for k in ("cluster", "expected_services", "workloads", "cpu_threshold")])
exec(body, state)
cpu = dict(frontend=65, backend=85, database=90, cache=45, monitoring=70)
expected = dict(deployed_services=set(cpu), missing_services={"worker"},
                unexpected_services={"monitoring"}, healthy_services=["frontend", "database", "monitoring"],
                unhealthy_services=["backend", "cache"], service_cpu_usage=cpu,
                high_cpu_services={"backend": 85, "database": 90}, total_desired_replicas=12,
                total_ready_replicas=8, total_replica_shortage=4)
for key, value in expected.items():
    if state[key] != value or type(state[key]) is not type(value):
        sys.exit("Check failed for " + key)
if before != repr([state[k] for k in ("cluster", "expected_services", "workloads", "cpu_threshold")]):
    sys.exit("Input changed")
state["workloads"] = [("extra", 1, 3, 80), ("short", 3, 1, 10)]
exec(body, state)
if state["total_replica_shortage"] != 2:
    sys.exit("Surplus check failed")

heading = "## Week 1, Day 3 — Python collections"
record = f"""

{heading}

Completed 2026-12-23. All ten workload inspection requirements passed after reinforcement.

| Competency | Assessment evidence |
|---|---|
| Lists | Mutation, binding, adding, removing, search, sorting, copying, repetition and comprehensions. Final slicing and slice assignment 6/6. |
| Tuples | Fundamentals 4/4, unpacking 5/5, starred unpacking 5/6, nested mutability 5/5, operations 8/8. |
| Dictionaries | Fundamentals 7/7, get 4/4 submitted, updating 4/4, removal 8/8, membership 9/9, views 8/8, iteration 6/6. |
| Dictionary applications | Comprehensions 3/3, nesting 7/8, copies 5/5, merging 4/4, setdefault 6/6, grouping passed. |
| Sets | Fundamentals 8/8, mutation 9/9, operations 5/5, relationships 10/10. |
| Hashability | Foundational. Final outcomes 4/4 with clarification on hashing the outer set. |
| Collection selection | 8/8 DevOps scenarios. |

Scores include reinforcement. Strengths include clarifying requirements, handling shared references, comparing deployment sets and aggregating in one pass.

### devops-platform-inspector

Exercise in {folder.name}/workload_inspector.py. Python {platform.python_version()} verified R1–R10, input preservation and surplus isolation.

- R1–R3 found five deployments, missing worker and unexpected monitoring.
- R4–R5 preserved input order. Healthy services were frontend, database and monitoring. Backend and cache had replica shortages.
- R6–R7 mapped CPU usage and flagged backend at 85% and database at 90%.
- R8–R10 counted 12 desired, 8 ready and 4 missing replicas. Each workload contributes only its positive shortage.

Review dictionary comprehension syntax, statement versus expression, tuple field selection, indentation, in-place return values, hashability and sum(). Generator expressions remain a future topic.

### Day 4 chat handoff

Continue Week 1 Day 4 of my competency-driven Python 3.12+ DevOps training. Days 1–3 are complete. Follow the existing roadmap, otherwise start with control flow. Begin with a brief diagnostic on familiar concepts. Use the workload inspector for practical work. Teach one concept at a time, explain mutation, return values and exceptions, and wait for independent attempts. Group questions and specify whether they are sequential or independent. Prefer clear code, accept explicit loops and avoid C/C++ comparisons unless requested. End with one local Codex update prompt and a fresh Day 5 handoff.
"""
folder.mkdir(exist_ok=True)
if not target.exists():
    with target.open("x") as f:
        f.write(source)
if heading not in old:
    with master.open("a") as f:
        f.write(record)
print("Checks passed on Python", platform.python_version(), target, master)
