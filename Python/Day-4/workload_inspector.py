"""Day 4 — devops-platform-inspector workload exercise."""

services = ["api", "database", "frontend", "cache", "worker"]
desired_replicas = [3, 2, 3, 2, 4]
ready_replicas = [3, 0, 2, 2, 4]
cpu_usage = [45, 30, 85, 95, 65]

workloads = list(zip(
    services,
    desired_replicas,
    ready_replicas,
    cpu_usage,
    strict=True,
))

cpu_statuses = []
workload_statuses = []

for service_name, desired, ready, cpu in workloads:
    if ready == 0:
        workload_status = "Unavailable"
    elif ready < desired:
        workload_status = "Degraded"
    else:
        workload_status = "Healthy"

    workload_statuses.append(workload_status)

    if cpu >= 90:
        cpu_status = "Critical"
    elif cpu >= 70:
        cpu_status = "Warning"
    else:
        cpu_status = "Normal"

    cpu_statuses.append(cpu_status)

for index, (service_name, workload_status, cpu_status) in enumerate(
    zip(services, workload_statuses, cpu_statuses, strict=True),
    start=1,
):
    print(f"{index}. {service_name}: {workload_status}, CPU: {cpu_status}")

service_workload_status = list(zip(
    services, workload_statuses, strict=True
))

unready_services = [
    service_name
    for service_name, workload_status in service_workload_status
    if workload_status in ["Unavailable", "Degraded"]
]

total_replica_shortage = 0

for desired, ready in zip(
    desired_replicas, ready_replicas, strict=True
):
    if desired > ready:
        total_replica_shortage += desired - ready

print(f"Unhealthy workloads: {unready_services}")
print(f"Total replica shortage: {total_replica_shortage}")
