nodes = ["DEV-GKE", "PROD-GKE", "STAGING-EKS", "PROD-EKS"]
cpu_usages = [25, 80, 45, 95, 60]

# A
result = [node.lower() for node in nodes]

# B
result = [cpu for cpu in cpu_usages if cpu >= 80]

# C
result = [cpu * 2 for cpu in cpu_usages]

# D
result = [node.lower() for node in nodes if node.startswith("PROD")]

# E
result = [[0] for _ in range(3)]
result[1][0] = 50
