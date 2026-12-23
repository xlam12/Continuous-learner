# 3.3.13 — Grouping Data with setdefault()
# This is a practical technique for aggregating infrastructure data.

# Suppose we want to group Kubernetes pods by namespace.

pods = [
    ("production", "api-01"),
    ("development", "web-01"),
    ("production", "api-02"),
    ("development", "web-02"),
]

# Approach 1 — Explicit implementation

grouped = {}

for namespace, pod in pods:
    if namespace not in grouped:
        grouped[namespace] = []

    grouped[namespace].append(pod)


# Approach 2 — Using setdefault()

grouped = {}

for namespace, pod in pods:
    grouped.setdefault(namespace, []).append(pod)

# result:
# {
#     "production": ["api-01", "api-02"],
#     "development": ["web-01", "web-02"],
# }

