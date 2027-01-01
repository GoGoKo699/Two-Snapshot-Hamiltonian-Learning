"""Can two uncalibrated symmetric clocks learn an interacting chain?"""
import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
H = .6*np.kron(Z, Z)+.8*np.kron(X, I)+.3*np.kron(I, X)
w, v = np.linalg.eigh(H)

def channel(t):
    U = (v*np.exp(-1j*t*w)) @ v.T
    return np.kron(U.conj().T, U.T)

def mean(t, s):
    return (channel(t-s)+channel(t+s))/2

g = .027
A, B = mean(.7, .008), mean(.7+g, .023)
L = A.conj().T @ B
C = L @ channel(-g)
assert np.linalg.norm(C-C.conj().T) < 1e-10
print("Direct common-law residual", np.linalg.norm(B-A@channel(g)))
assert np.linalg.norm(B-A@channel(g)) > 1e-5
print("OK")
