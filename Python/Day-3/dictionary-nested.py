# 1. Accessing nested values
cluster = {
    "name": "prod-gke",
    "region": "us-west1",
    "node_pool": {
        "machine_type": "e2-medium",
        "node_count": 3,
        "autoscaling": True,
    },
}

cluster["name"]
# "prod-gke"

cluster["node_pool"]["machine_type"]
# "e2-medium"

cluster["node_pool"]["node_count"]
# 3

node_pool = cluster["node_pool"]

machine_type = node_pool["machine_type"]
node_count = node_pool["node_count"]


# 2. Updating nested values

cluster["node_pool"]["node_count"] = 5

# 3. Adding nested entries

cluster["node_pool"]["disk_size_gb"] = 100


# 4. Removing nested entries
del cluster["node_pool"]["autoscaling"]

# 5. Object binding still applies

node_pool = cluster["node_pool"]
node_pool["node_count"] = 10

# cluster["node_pool"]["node_count"] is now 10


