"""Independent graph-component construction of the same complete blocks."""
import json,hashlib

def certificate(r):
    n=r**4
    def digits(v):
        answer=[]
        for power in (r**3,r**2,r,1):
            answer.append(v//power);v%=power
        return answer
    def encode(a):
        value=0
        for x in a:value=r*value+x
        return value
    edges=[(i,(i+1)%4) for i in range(4)]
    components=[]
    for first,second in edges:
        unused=set(range(n));parts=[]
        while unused:
            start=min(unused);unused.remove(start)
            queue=[start]
            for point in queue:
                a=digits(point)
                for axis in (first,second):
                    for value in range(r):
                        b=a.copy();b[axis]=value
                        neighbor=encode(b)
                        if neighbor in unused:
                            unused.remove(neighbor);queue.append(neighbor)
            parts.append(sorted(queue))
        parts.sort()
        incidence=[[point in part for part in parts] for point in range(n)]
        assert all(sum(row)==1 for row in incidence)
        assert {len(part) for part in parts}=={r**2}
        assert len(parts)==r**2
        assert all(row.count(False)==r**2-1 for row in incidence)
        components.append(parts)
    components.sort()
    distinct=set(tuple(part) for family in components for part in family)
    assert len(distinct)==4*r**2
    digest=hashlib.sha256(json.dumps(components,separators=(',',':')).encode()).hexdigest()
    return dict(r=r,points=n,coatoms=len(distinct),parallel_classes=len(components),blocks_per_class=r**2,block_size=r**2,binary_key_entropy_lower_bound_bits=r**2,blocks_sha256=digest,canonical_blocks=components)

def main():
    return [certificate(r) for r in [2,3]]

if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))

