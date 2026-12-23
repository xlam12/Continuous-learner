# Project: devops-platform-inspector
# Scenario: Kubernetes workload inspection

from tkinter.font import names


cluster = {
    "name": "prod-gke",
    "region": "us-west1",
    "environment": "production",
}

expected_services = {
    "frontend",
    "backend",
    "database",
    "cache",
    "worker",
}

# Each tuple contains:
# (service_name, desired_replicas, ready_replicas, cpu_usage_percent)

workloads = [
    ("frontend", 3, 3, 65),
    ("backend", 4, 2, 85),
    ("database", 2, 2, 90),
    ("cache", 2, 0, 45),
    ("monitoring", 1, 1, 70),
]

cpu_threshold = 80


# | ID | Requirement | Expected data type |
# |---|---|---|
# | R1 | Extract all deployed service names | `set` |
# | R2 | Identify missing expected services | `set` |
# | R3 | Identify unexpected deployed services | `set` |
# | R4 | Collect healthy service names in input order | `list` |
# | R5 | Collect unhealthy service names in input order | `list` |
# | R6 | Map each service name to its CPU usage | `dict` |
# | R7 | Map services with CPU usage ≥ 80% to their CPU usage | `dict` |
# | R8 | Calculate the total desired replica count | `int` |
# | R9 | Calculate the total ready replica count | `int` |
# | R10 | Calculate the total replica shortage across workloads | `int` |

#Extract all deployed service names
