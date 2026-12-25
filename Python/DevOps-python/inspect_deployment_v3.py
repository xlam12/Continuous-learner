import json

import sys


#================================

def load_deployments(filename: str) -> list[dict]:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        
    except FileNotFoundError as error:
        print(f"{filename} does not exist.  Error: {error}")
        sys.exit(1)
    except json.JSONDecodeError as error:
        print(f"Json data format error: {error}")
        sys.exit(1)

    return data["items"]


def is_healthy(desired:int, available: int) -> bool:
    return available >= desired


def inspect_deployments(deployments:list[dict]) -> None:
    print(f"{'Deployment':<20} {'Available/Desired':>20} {'Status':>8}")
    print("-" * 50)
    
    healthy_count=0
    unhealthy_count=0
    health_status = ""

    for deployment in deployments:
        name = deployment['metadata']['name']
        desired = deployment['spec']['replicas']
        available = deployment.get('status',{}).get('availableReplicas',0)
        
        if is_healthy(desired, available):
            healthy_count += 1
            health_status = f"Healthy"
        else:
            unhealthy_count += 1
            health_status = f"Unhealthy"
            
        print(f"{name:<20}{desired:<10}{available:<10}{health_status}")
    
    
            
    print(f"Total deployments: {len(deployments)}")
    print(f"Healthy: {healthy_count}")
    print(f"Unhealthy: {unhealthy_count}")    

#=========================================
filename="deployment.json"
deployments=load_deployments(filename)
inspect_deployments(deployments)

