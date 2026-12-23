# 1. Basic syntax

# List comprehension
# [expression for item in iterable]


# Dictionary comprehension
# {key_expression: value_expression for item in iterable}



# 2. Creating a dictionary

services = ["frontend", "backend", "database"]

replicas = {service: 1 for service in services}

# {"frontend": 1, "backend": 1, "database": 1}

# Equivalent explicit implementation:

replicas = {}

for service in services:
    replicas[service] = 1


# 3. Transforming values

replicas = {
    "frontend": 2,
    "backend": 3,
    "database": 1,
}

scaled = {
    service: count * 2
    for service, count in replicas.items()
}

# {"frontend": 4, "backend": 6, "database": 2}


# 4. Filtering entries


metrics = {
    "cpu": 85,
    "memory": 90,
    "disk": 70,
}

alerts = {
    resource: usage
    for resource, usage in metrics.items()
    if usage >= 80
}

# {"cpu": 85, "memory": 90}


# 5. Transforming keys

result = {
    key.upper(): value
    for key, value in metrics.items()
}

# {"CPU": 85, "MEMORY": 90, "DISK": 70}

