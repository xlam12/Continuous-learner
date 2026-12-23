"""Day 3 — devops-platform-inspector workload exercise."""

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
