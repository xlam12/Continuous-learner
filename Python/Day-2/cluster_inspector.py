raw_cluster_name = "  PROD-GKE-US-WEST1  "
raw_node_count = " 5 "
raw_cpu_usage = "78.456"
raw_memory_usage = "0.6845"

#raw_cluster_name = "QA-GKE-US-WEST1"
#raw_node_count = "0"

# raw_cpu_usage = "101"

# raw_memory_usage = "1.01"

raw_cpu_usage="100"
raw_memory_usage="1"


#cluster naming convention is:
#<environment>-<platform>-<region>
#=============================================

cluster_name=raw_cluster_name.strip().lower() 

environment, platform, region = cluster_name.split('-', 2)

node_count=int(raw_node_count.strip())

cpu_usage=float(raw_cpu_usage)
memory_usage=float(raw_memory_usage)

is_env_valid=environment in ['dev', 'staging', 'prod']

is_node_count_valid=node_count > 0

is_cpu_valid = 0.00 <= cpu_usage <= 100.00

is_mem_usage_valid = 0.00 <= memory_usage <= 1.00

config_status = "INVALID"
if is_env_valid and is_node_count_valid and is_cpu_valid and is_mem_usage_valid:
	config_status = "VALID"

print("Kubernetes Cluster Report")
print('-' * len("Kubernetes Cluster Report"))
print(f"{'Cluster:':<15}{cluster_name}")
print(f"{'Environment:':<15}{environment}")
print(f"{'Platform:':<15}{platform}")
print(f"{'Region:':<15}{region}")
print(f"{'Nodes:':<15}{node_count}")
print(f"{'CPU Usage:':<15}{cpu_usage:.2f}%")
print(f"{'Memory Usage:':<15}{memory_usage:.2%}")
print(f"{'Status:':<15}{config_status}")
