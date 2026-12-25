import json

import sys


filename="deployment.json"
try:
    with open("deployment.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    
except FileNotFoundError as error:
    print(f"{filename} does not exist.  Error: {error}")
    sys.exit(1)
except json.JSONDecodeError as error:
    print(f"Json data format error: {error}")
    sys.exit(1)


print(f"{'Deployment':<20} {'Available/Desired':>5} {'Status':>8}")
print("-" * 35)

healthy_count=0
unhealthy_count=0

for deployment in data['items']:
    name = deployment['metadata']['name']
    desired = deployment['spec']['replicas']
    available = deployment.get('status',{}).get('availableReplicas',0)
    
    if available < desired:
        health="Unhealthy"
        unhealthy_count += 1
    else:
        health="Healthy"
        healthy_count += 1
        
    print(f"{name:<20}{desired}{available:<20}{health}")


        
print(f"Total deployments: {len(data['items'])}")
print(f"Healthy: {healthy_count}")
print(f"Unhealthy: {unhealthy_count}")
