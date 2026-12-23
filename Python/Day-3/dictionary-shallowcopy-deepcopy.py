# 2. Shallow copy — copy()

a = {"cpu": 80}
b = a.copy()

b["cpu"] = 95

# a = {"cpu": 80}
# b = {"cpu": 95}

# The outer dictionaries are independent. Nested objects remain shared.
a = {"metrics": {"cpu": 80}}
b = a.copy()

b["metrics"]["cpu"] = 95

# a = {"metrics": {"cpu": 95}}
# b = {"metrics": {"cpu": 95}}



# 3. Deep copy — deepcopy()

from copy import deepcopy

a = {"metrics": {"cpu": 80}}
b = deepcopy(a)

b["metrics"]["cpu"] = 95

# a = {"metrics": {"cpu": 80}}
# b = {"metrics": {"cpu": 95}}


