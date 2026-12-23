#Python Day-3
# 3.3.12 — Dictionary setdefault()
#1. Missing key

config = {"replicas": 3}

result = config.setdefault("timeout", 30)

# result = 30
# config = {"replicas": 3, "timeout": 30}


#2. Existing key

config = {"replicas": 3}

result = config.setdefault("replicas", 10)

# result = 3
# config = {"replicas": 3}



#3. Omitting the default value

config = {}

result = config.setdefault("region")

# result = None
# config = {"region": None}


#Example:
servers = {}

servers.setdefault("prod", []).append("web-01")
servers.setdefault("prod", []).append("web-02")
servers.setdefault("dev", []).append("web-03")

#Result:
# servers = {
#     "prod": ["web-01", "web-02"],
#     "dev": ["web-03"],
# }
