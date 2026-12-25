


import json
import sys


filename="deployment.json"
try:
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError as error:
    print(f"File {filename} does not exist.  Error: {error}")
    sys.exit(1)
except json.JSONDecodeError as error:
    print(f"Json data format Error: {error}")
    sys.exit(1)

name=data['metadata']['name']
namespace=data['metadata']['namespace']
desired=data['spec']['replicas']

ready = data.get("status", {}).get("readyReplicas", 0)

print(f"Deployment: {namespace}/{name}")
print(f"Desired replicas: {desired}")
print(f"Ready replicas: {ready}")


if ready < desired:
    print("Health: UNHEALTHY")
else:
    print("Health: HEALTH")