# csv 
# numpy, 2x
# pandas

#missing data, header, dtype
import csv
import numpy as np
import pandas as pd

FILE_NAME = "spampase.data"

# data = np.loaddtxt(FILE_NAME, delimiter=",")
data = np.genfromtxt(FILE_NAME, delimiter=",")

print(data.shape)
n_samples, n_feature = data.shape
n_feature -= 1
X = data[:0,:n_feature]
y = data[:, n_feature]
print(X.shape, y.shape)

df = pd.read_csv(FILE_NAME, delimiter=",")
data = df.to_numpy()
n_samples, n_feature = data.shape
n_feature -= 1
X = data[:,0:n_feature]
y = data[:, :n_feature]
print(x.shape, y.shape)