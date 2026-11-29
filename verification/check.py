"""Exact diagnostics for the threshold table and the bounded natural labels."""
from itertools import combinations_with_replacement, product
from random import Random

LAM = "lambda"
OMG = "omega"
D = tuple(range(12)) + (LAM, OMG)
def key(x):
    if x == OMG: return (2, 0)
    if x == LAM: return (1, 0)
    return (0, x)

def sup_type(f):
    seq, typ = f
    return seq[-1] if typ == 'finite' else (LAM if typ == 'linear' else OMG)

def at(f, x):
    seq, typ = f
    if x == LAM: return sup_type(f)
    if x == OMG: return seq[-1] if typ == 'finite' else OMG
    if x < len(seq): return seq[x]
    if typ == 'finite': return seq[-1]
    if typ == 'linear': return seq[-1] + x - len(seq) + 1
    return OMG

def star_oracle(f, a):
    seq, typ = f
    if a == 0: return 0
    if a == LAM or a == OMG:
        if typ == 'jump':
            return next(i for i in range(1,len(seq)+1) if at(f,i)==OMG)-1
        return LAM if a == LAM and typ == 'linear' else OMG
    for i in range(1, len(seq) + a + 2):
        if key(at(f,i)) >= key(a): return i-1
    # A linear tail has crossed by the scan limit. Otherwise the tail
    # is constant and the loop has inspected its constant value.
    assert typ == 'finite'
    return OMG

def star_rule(a,b):
    if isinstance(b,int):
        return b, a if isinstance(a,int) else OMG
    if isinstance(a,int): return OMG,a
    if a==OMG or b==LAM: return LAM,OMG
    return OMG,OMG

n=0
for seq0 in combinations_with_replacement(range(7),5):
    seq=(0,)+seq0
    cases=[(seq,t) for t in ('finite','linear','jump')]
    cases += [(seq[:i] + (OMG,)*(len(seq)-i),'jump') for i in (1,3,5)]
    for f in cases:
        for a,b in product(D,D[1:]):
            x,y=star_rule(a,b)
            assert (key(star_oracle(f,a)) >= key(b)) == (key(at(f,x)) < key(y)), (f,a,b)
            n+=1
print(f'{n:,} exact involution threshold comparisons passed')

r=Random(3564)
for _ in range(10000):
    nums=[0]+[r.randrange(1,10**12) for _ in range(30)]
    edges=[(x,x+1) for x in nums if r.randrange(2)]
    vals=nums+[y for _,y in edges]
    rank={v:i for i,v in enumerate(sorted(set(vals)))}
    assert rank[0]==0
    assert all(rank[b]==rank[a]+1 for a,b in edges)
    assert all((a<b)==(rank[a]<rank[b]) for a,b in zip(vals,reversed(vals)))
print('10,000 exact successor/rank diagnostics passed')
