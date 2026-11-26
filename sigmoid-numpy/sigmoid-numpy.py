import numpy as np

def sigmoid(x) :
    x= np.asarray(x)
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    s = sigmoid(x)
    return s * (1 - s)

print(sigmoid(np.array([-4.0, 0.0, 4.0])))
    