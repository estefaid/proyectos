
from sklearn.datasets import load_iris
import pandas as pd
import numpy as np
iris = load_iris()
x = pd.DataFrame(data=iris.data, columns=iris.feature_names)
x["target"] = iris.target

print(x)