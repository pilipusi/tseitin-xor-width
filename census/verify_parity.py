"""Check bounded parity certificates and expand successful traces to resolution."""
import itertools
import json
from pathlib import Path
import sys

def require(condition, message):
    if not condition:
        raise ValueError(message)

def popcount(mask):
    return bin(mask).count('1')

def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()
        mask ^= bit

def graph_inputs(n, edges, pairs, charge):
    require(type(n) is int and n>=4 and type(charge) is int and 0<=charge<n, "vertex count or charge")
    require(all(0<=a<b<n for a,b in edges), "invalid edge")
    require(len({tuple(e) for e in edges})==len(edges)==3*n//2, "edge count or repeated edge")
    adjacency=[[] for _ in range(n)]
    masks=[0]*n
    for i,(a,b) in enumerate(edges):
        adjacency[a].append(b)
        adjacency[b].append(a)
        masks[a] |= 1<<i
        masks[b] |= 1<<i
    require(all(len(row)==3 for row in adjacency),"degrees")
    colors={0:0}
    queue=[0]
    for a in queue:
        for b in adjacency[a]:
            if b not in colors:
                colors[b]=1-colors[a]
                queue.append(b)
    require(len(colors)==n,"disconnected")
    used=[e for pair in pairs for e in pair]
    require(len(used)==len(set(used)) and all(0<=e<len(edges) for e in used),"not a partial matching")
    for i,(a,b) in enumerate(pairs):
        masks.append((1<<a)|(1<<b)|(1<<(len(edges)+i)))
    return masks,all(colors[a]!=colors[b] for a,b in edges)

def verify_rows(rows,masks,charge,width,closed):
    expected={(s, 1<<i) for i,s in enumerate(masks)}
    found=set()
    labels=set()
    for i,(support,label,parents) in enumerate(rows):
        require(0<label<1<<len(masks) and label not in labels, "invalid or duplicate coefficient label")
        require(support>=0 and popcount(support)<=width, "equation width")
        labels.add(label)
        found.add((support,label))
        if parents is None:
            require((support,label) in expected,"seed mismatch")
        else:
            a,b=parents
            require(0<=b<a<i,"parent index or order")
            A,u,_=rows[a]
            B,v,_=rows[b]
            require(A&B and popcount(A|B)<=width+1,"invalid union or pivot")
            require((support,label)==(A^B,u^v),"invalid inference")
        require(not closed or support!=0,"contradiction in purported fixed point")
    if closed:
        require(expected <= found,"missing seed")
        for i,(A,u,_) in enumerate(rows):
            for j in range(i):
                B,v,_=rows[j]
                if A&B and popcount(A|B)<=width+1:
                    require(u^v in labels,"fixed point omits an applicable inference")
    else:
        require(bool(rows) and rows[-1][0]==0 and (rows[-1][1]>>charge)&1,"no final contradiction")

def parity_cnf(support,rhs):
    variables=tuple(indices(support))
    for bits in itertools.product((0,1),repeat=len(variables)):
        if sum(bits)%2!=rhs:
            yield frozenset(-v if bit else v for v,bit in zip(variables,bits))

def ancestors(rows):
    needed={len(rows)-1}
    for i in range(len(rows)-1,-1,-1):
        parents=rows[i][2]
        if i in needed and parents is not None:
            needed.update(parents)
    return needed

def expand_and_check(rows,charge,width):
    """Construct ordinary resolution lines, checking every emitted step."""
    lines=[]
    lookup={}
    def add(clause,parents=None,pivot=None):
        require(len(clause)<=width and not any(-lit in clause for lit in clause),"literal width or tautology")
        if parents is not None:
            A,B=(lines[i][0] for i in parents)
            require((pivot in A and -pivot in B) or (-pivot in A and pivot in B),"missing literal pivot")
            require((A|B)-{pivot,-pivot}==clause,"incorrect literal resolvent")
        if clause not in lookup:
            lookup[clause]=len(lines)
            lines.append((clause,parents,pivot))
        return lookup[clause]
    needed=ancestors(rows)
    for i,(support,label,parents) in enumerate(rows):
        if i not in needed:
            continue
        rhs=(label>>charge)&1
        if parents is None:
            for clause in parity_cnf(support,rhs):
                add(clause)
            continue
        a,b=parents
        A,u,_=rows[a]
        B,v,_=rows[b]
        common=list(indices(A&B))
        pivot,other=common[0],common[1:]
        for target in parity_cnf(support,rhs):
            values={abs(lit):int(lit<0) for lit in target}
            def derive(i):
                if i==len(other):
                    cs=[]
                    for L,bit in ((A,(u>>charge)&1),(B,(v>>charge)&1)):
                        variables=tuple(indices(L))
                        wrong=1^(bit^(sum(values[x] for x in variables if x!=pivot)%2))
                        clause=frozenset(-x if (wrong if x==pivot else values[x]) else x for x in variables)
                        cs.append(lookup[clause])
                    return add((lines[cs[0]][0]|lines[cs[1]][0])-{pivot,-pivot},cs,pivot)
                p=other[i]
                values[p]=0
                left=derive(i+1)
                values[p]=1
                right=derive(i+1)
                return add((lines[left][0]|lines[right][0])-{p,-p},[left,right],p)
            line=derive(0)
            require(lines[line][0]==target,"incorrect derived parity clause")
    require(frozenset() in lookup,"ordinary resolution did not reach the empty clause")
    return lines

def main():
    base=Path(__file__).resolve().parent
    paths=[Path(p) for p in sys.argv[1:]] or sorted((base/'certificates').glob('*.json'))
    for path in paths:
        d=json.loads(path.read_text())
        charge=d['odd_charge_vertex']
        width=d['width']
        masks,bipartite=graph_inputs(d['n'],d['edges'],d.get('pairs',[]),charge)
        lower,upper=d['lower_closure'],d['upper_trace']
        verify_rows(lower,masks,charge,width-1,True)
        verify_rows(upper,masks,charge,width,False)
        lines=expand_and_check(upper,charge,width)
        print(f"{path.stem}: W={width}, bipartite={bipartite}, lower fixed point {len(lower)}, ordinary proof {len(lines)} lines")
if __name__=='__main__':
    main()
