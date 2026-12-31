import numpy as np
from scipy.linalg import expm
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
H=np.kron(X,Z)+.2*np.kron(Z,X)+.4*np.kron(Z,np.eye(2))
P=np.kron(Z,np.eye(2))
def V(t,A):
    U=expm(1j*t*H)
    return U@A@U.conj().T
def mean(t,A,s):
    return (2*V(t-s,A)+V(t+2*s,A))/3
a=mean(.8,V(.01,P),.02)
b=mean(.81,P,.02)
assert np.linalg.norm(a-b)<1e-12
assert np.linalg.norm(a-mean(.81,P,.03))>1e-4
print("Shared skewed jitter composes, changed jitter fails")
