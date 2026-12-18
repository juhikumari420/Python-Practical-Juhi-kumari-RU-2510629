# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 4
# Question: 4.3

import numpy as np

# 1. 120 random numbers
data = np.random.randint(100, 1000, 120).astype(float)

# 2. Reshape
a = data.reshape(30, 4)          # 30 din, 4 stores
weekly = data.reshape(3, 10, 4)
print("Shapes:", a.shape, weekly.shape)

# 3. Column wise 
print("Store sum:", a.sum(axis=0))
print("Store mean:", a.mean(axis=0))
print("Store std:", a.std(axis=0))
print("Store argmax:", a.argmax(axis=0))

# 4. Row wise 
print("Day sum:", a.sum(axis=1))
print("Day mean:", a.mean(axis=1))
print("Day std:", a.std(axis=1))
print("Day argmax:", a.argmax(axis=1))

# 5. Slicing
print("First week:\n", a[:7])
print("Store 1:", a[:, 0])

# 6. Outliers
limit = np.percentile(a, 90)
print("Outliers:", a[a > limit])

# 7. Broadcasting
print("With 18% tax:\n", a[:3] * 1.18)

# 8. Invalid value replace with median
a[0, 0] = -1
print("Before:", a[0])
a[a < 0] = np.median(a[a >= 0])
print("After:", a[0])