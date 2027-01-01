from math import cos,sin
def solve(t,w):
    xs=[-.2,-.1,0,.1,.2]
    rhs=[1,0,.02]+[sum(f((1-w)*t+x) for x in xs)/5 for f in (cos,sin)]
    a=[[f(x) for x in xs]+[b] for f,b in zip([lambda x:1,lambda x:x,lambda x:x*x,lambda x:cos(w*x),lambda x:sin(w*x)],rhs)]
    for i in range(5):
        k=max(range(i,5),key=lambda k:abs(a[k][i]))
        a[i],a[k]=a[k],a[i]
        a[i]=[x/a[i][i] for x in a[i]]
        for k in range(5):
            if k!=i:a[k]=[x-a[k][i]*y for x,y in zip(a[k],a[i])]
    p=[r[-1] for r in a]
    assert min(p)>0 and abs(sum(p)-1)<1e-9
    for f in cos,sin:
        assert abs(sum(y*f(w*(t+x)) for x,y in zip(xs,p))-sum(f(t+x) for x in xs)/5)<1e-10
    return p
assert solve(.4,1.00001)!=solve(.5,1.00001)
print('Two distinct centered clocks reproduce both channels')
