from copy import deepcopy

a = [[10, 20], [30, 40]]

# A
b = a
a.append([50, 60])

# B
b = a.copy()
a.append([50, 60])

# C
b = a.copy()
a[0][1] = 99

# D
b = deepcopy(a)
a[0][1] = 99

# E
b = a.copy()
a[0] = [100, 200]