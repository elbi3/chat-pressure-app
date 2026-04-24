import sys
import numpy as np
import pandas as pd

print("-------------------------")
print("interpreter:")
print(sys.executable)
print("-------------------------")
print("\nNumPy test:")
arr = np.array([1,2,3])
print(arr*10)
print("-------------------------")
print("\nPandas test:")
df = pd.DataFrame({"name":["A","B"], "score": [95,88]})
print(df)
print("-------------------------")

print("\nSuccess: environment works.")