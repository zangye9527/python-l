# import numpy as np
# numbers=np.array([1,2,3,4,5])

# print(numbers*2)

# print(np.mean(numbers))
# print(np.max(numbers))
# print(np.min(numbers))
# print(np.sum(numbers))

import pandas as pd

data = {
    "name": ["Tom", "Amy", "Jack"],
    "score": [90, 85, 95]
}
df = pd.DataFrame(data)
print(df["score"].mean())

print(df["score"].max())

print(df[df["score"] >= 90])

print(df["score"]+5)