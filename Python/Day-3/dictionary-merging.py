# 1. Merge operator |

defaults = {
    "replicas": 2,
    "timeout": 30,
    "logging": True,
}

production = {
    "replicas": 5,
    "region": "us-west-2",
}

config = defaults | production

# When duplicate keys exist, the right-hand dictionary takes precedence.
# Result:

config = {
    "replicas": 5,
    "timeout": 30,
    "logging": True,
    "region": "us-west-2",
}


# 2. In-place merge operator |=


defaults = {"replicas": 2, "timeout": 30}
production = {"replicas": 5}

defaults |= production

# defaults = {"replicas": 5, "timeout": 30}

# This is equivalent to calling defaults.update(production) for these dictionaries.


# 3. Merging multiple dictionaries

defaults = {"replicas": 1, "timeout": 30}
staging = {"replicas": 3}
overrides = {"replicas": 5, "timeout": 60}

config = defaults | staging | overrides

# {"replicas": 5, "timeout": 60}


# 4. Merging nested dictionaries

a = {"metrics": {"cpu": 80, "memory": 90}}
b = {"metrics": {"cpu": 50}}

result = a | b

# {"metrics": {"cpu": 50}}





