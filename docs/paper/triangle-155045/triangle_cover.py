"""Check a refitted two-stage field, inheriting the recorded 1.55 prefix certificate."""
import argparse
import json
from fractions import Fraction as F
from math import ceil, gcd
from pathlib import Path

import numpy as np
from numba import njit, prange, set_num_threads

from hashlib import sha256

HERE = Path(__file__).resolve().parent
D = F(30397,50000)
UNIT = 10**6


def rectangles(ids):
    # Disjoint equal-label runs, merging identical runs on consecutive rows.
    edges={}
    result=[]
    for i in range(len(ids)+1):
        new={}
        if i<len(ids):
            row=ids[i]
            stops=np.r_[0,np.flatnonzero(row[1:]!=row[:-1])+1,len(row)]
            for a,b in zip(stops,stops[1:]):
                key=(int(a),int(b),int(row[a]))
                new[key]=edges.get(key,i)
        for (a,b,lab),start in edges.items():
            if (a,b,lab) not in new:
                result.append((start,i,a,b,lab))
        edges=new
    return np.array(result,np.int64)


@njit
def maximum_piecewise(knots,values,slopes,lo,hi):
    # The projection vanishes outside its knots.
    lo=max(lo,knots[0])
    hi=min(hi,knots[-1])
    if lo>hi:
        return 0
    a=np.searchsorted(knots,lo,side='right')-1
    b=np.searchsorted(knots,hi,side='right')-1
    peak=max(values[a]+(lo-knots[a])*slopes[a],values[b]+(hi-knots[b])*slopes[b])
    for k in range(a+1,b+1):
        peak=max(peak,values[k])
    return peak


@njit(parallel=True)
def ray_upper(rects,points,cell,coord,n,anchor_lo,anchor_hi):
    # Coordinates and intercept numerators are integers. For the middle slope
    # expand each donor vertically by its own distance to the receiver / (2n).
    out=np.zeros((len(points),4*n),np.int32)
    for ray in prange(2*n):
        k,neg=ray//2,ray%2
        num,den=2*k+1,2*n
        events=np.empty(4*len(rects),np.int64)
        jumps=np.empty_like(events)
        for idx in range(len(rects)):
            lx,rx,ly,ry,height=rects[idx]
            if neg:
                ly,ry=coord-ry,coord-ly
            dist=max(abs(rx-anchor_lo),abs(lx-anchor_hi))
            # Intercept in units of den, so the slope error needs no rounding.
            first=den*ly-num*rx-dist
            dx=num*(rx-lx)
            dy=den*(ry-ly)+2*dist
            for j,(pos,sign) in enumerate(((first,1),(first+dx,-1),
                                           (first+dy,-1),(first+dx+dy,1))):
                events[4*idx+j]=pos
                jumps[4*idx+j]=sign*height
        order=np.argsort(events)
        knots=events[order]
        slopes=np.cumsum(jumps[order])
        values=np.zeros(len(knots),np.int64)
        for j in range(1,len(knots)):
            values[j]=values[j-1]+(knots[j]-knots[j-1])*slopes[j-1]
        for p in range(len(points)):
            for swap in range(2):
                x,y=points[p,swap]*cell,points[p,1-swap]*cell
                if neg:
                    y=coord-y-cell
                lo=den*y-num*(x+cell)
                hi=den*(y+cell)-num*x
                peak=maximum_piecewise(knots,values,slopes,lo,hi)
                out[p,2*ray+swap]=(peak+num*coord-1)//(num*coord)
    return out


def projected(rects,points,cell,coord,n):
    if not len(rects):
        return np.zeros((len(points),4*n),np.int32)
    # Bound both the finite-difference slope sum and its product with an
    # event spacing. The represented projection itself is nonnegative.
    weight=sum(map(int,rects[:,4]))
    assert (4*n+6)*coord*4*weight<2**63
    chord=sum(int(b-a)*int(h) for a,b,_,_,h in rects)
    assert ceil(F(chord,coord))<2**31
    return ray_upper(rects,points,cell,coord,n,int(points.min())*cell,
                     (int(points.max())+1)*cell)


@njit(parallel=True)
def incoming(rects,points,coord,n):
    # All four chart integrals for the part with x+y <= the root's x+y.
    # Rectangles and points are in coordinates where a root box has side 1.
    out=np.empty((len(points),4*n),np.int32)
    for p in prange(len(points)):
        for swap in range(2):
            x,y=points[p,swap],points[p,1-swap]
            for neg in range(2):
                py=coord-y-1 if neg else y
                for k in range(n):
                    num,den=2*k+1,2*n
                    lo=den*py-num*(x+1)
                    hi=den*(py+1)-num*x
                    total=np.int64(0)
                    for j in range(len(rects)):
                        lx,rx,ly,ry,w=rects[j]
                        # The total scalar field is transpose symmetric, so
                        # each chart can use the same physical donor table.
                        rx=min(rx,x+1)
                        if lx>=rx:
                            continue
                        if neg:
                            ly,ry=coord-ry,coord-ly
                        dist=max(abs(lx-x-1),abs(rx-x))
                        a=max(num*lx,den*ly-dist-hi)
                        b=min(num*rx,den*ry+dist-lo)
                        total+=max(0,b-a)*w
                    out[p,4*k+2*neg+swap]=(total+num*coord-1)//(num*coord)
    return out


def capacity(rects,side,heights):
    # Heights have a common integer denominator. At a fixed primitive
    # slope the chord sum is affine between consecutive vertex intercepts.
    den=1
    from math import lcm
    for h in heights:
        den=lcm(den,h.denominator)
    weights=[int(h*den) for h in heights]
    row=[0]*side
    for a,b,c,d,lab in rects.tolist():
        for i in range(a,b):
            row[i]+=(d-c)*weights[lab]
    peak=F(max(row),side*den)
    for q in range(1,7):
        for p in range(1,q+1):
            if gcd(p,q)!=1:
                continue
            for neg in (False,True):
                events={}
                for a,b,c,d,lab in rects.tolist():
                    if neg:
                        c,d=side-d,side-c
                    first=q*c-p*b
                    dx,dy=p*(b-a),q*(d-c)
                    for at,sg in ((first,1),(first+dx,-1),(first+dy,-1),(first+dx+dy,1)):
                        events[at]=events.get(at,0)+sg*weights[lab]
                slope=value=best=0
                prev=min(events)
                for at,change in sorted(events.items()):
                    value+=(at-prev)*slope
                    best=max(best,value)
                    slope+=change
                    prev=at
                assert value==slope==0
                peak=max(peak,F(best,side*p*q*den))
    return max(peak,max(heights)/7)


def upper_layers(grid):
    """Positive slabs: dilating a common base height once avoids counting seams."""
    out=[]
    i=0
    while i<len(grid):
        end=i+1
        while end<len(grid) and np.array_equal(grid[i],grid[end]):
            end+=1
        stack=[]
        previous=0
        for j,level in enumerate([*grid[i],0]):
            delta=int(level)-previous
            if delta>0:
                stack.append((j,delta))
            while delta<0:
                start,available=stack.pop()
                w=min(available,-delta)
                out.append((i,end,start,j,w))
                if w<available:
                    stack.append((start,available-w))
                delta+=w
            previous=int(level)
        i=end
    pieces=np.asarray(out,np.int64).reshape(-1,5)
    rebuilt=np.zeros_like(grid)
    for a,b,c,d,v in pieces:
        rebuilt[a:b,c:d]+=v
    assert np.array_equal(rebuilt,grid)
    return pieces


def check(rec, record, threads):
    set_num_threads(threads)
    side = rec["side"]
    assert side == 160 and rec["base_multiplier_denominator"] == rec["suffix_unit_denominator"] == UNIT
    orig = json.loads((HERE.parent/"warped-wavefront"/"input.json").read_text())
    assert sha256(json.dumps([orig["heights"],orig["clock"]]).encode()).hexdigest() == "94b4853f4e939cd5094488e64ce7610e9054deaf9cf8148e098f293d0bc6c797"
    h = np.array(orig["heights"],dtype=np.int64)
    assert orig["height_denominator"] == 10000 and np.array_equal(h,h.T)
    h[18:,18:] += 400
    scale = F(50159,50000*10000)
    baseline = scale*F(int(h.sum()),400)
    assert baseline == F("1.550413937615")
    a,b = np.indices((side,side))
    ids = (a//8)*20 + b//8
    heights = [scale*int(v) for v in h.ravel()]
    for x,y,factor in rec["early_changes_with_transposes"]:
        assert 0<=x<=y<side and 0<=factor<=UNIT
        assert 2*(side-1)-x-y >= 8
        ids[x,y] = ids[y,x] = len(heights)
        heights.append(scale*int(h[x//8,y//8])*F(factor,UNIT))
    first_late = len(heights)
    discount = F(rec["suffix_scale"])
    assert discount == F(99,100)
    late = []
    for x,y,v in rec["suffix_with_transposes"]:
        assert type(v) is int and v>0
        ids[x,y] = ids[y,x] = len(heights)
        late.append((x,y))
        heights.append(discount*F(v,UNIT))
    domain = {(x,y) for x in range(side) for y in range(x+1) if 2*(side-1)-x-y<8}
    assert len(late)==len(domain) and set(late)==domain
    assert np.array_equal(ids>=first_late,2*(side-1)-a-b<8)
    assert np.array_equal(ids>=first_late,(ids>=first_late).T)
    assert all(0<=v<=6 for v in heights) and max(heights)/13<F(".8")
    counts=np.bincount(ids.ravel(),minlength=len(heights))
    masses=[val*F(int(c),side**2) for val,c in zip(heights,counts)]
    mass=sum(masses);prefix=sum(masses[:first_late])
    tiles=rectangles(ids)
    cap=capacity(tiles,side,heights)
    assert cap<F('1.995')
    # The original schedule can be refined on all these boundaries.
    # No rounding down is allowed in the geometry test.
    runits=100000
    units=np.array([ceil(runits*v) for v in heights],np.int64)
    pref=upper_layers(np.where(ids<first_late,units[ids],0))
    assert np.array_equal(units[ids],units[ids].T)
    tail=upper_layers(np.where(ids>=first_late,units[ids],0))
    mesh=10**24
    assert mesh%side==0
    peak=max(heights)
    eta=F(1,10**10)
    excess=2*peak/(mesh*eta)
    error=2*D*(2*peak*excess+excess**2+eta*peak**2)
    coords=np.array(late,np.int64)
    worst=F(0)
    stages=[]
    for stage in record["stages"]:
        level,n=stage["subdivision"],stage["angles"]
        assert level>0 and n>0
        root_side=side*level
        if stages:
            mult=level//stages[-1]['subdivision']
            assert level==stages[-1]['subdivision']*mult
        else:
            mult=level
        coords=np.vstack([mult*coords+(a,b) for a in range(mult) for b in range(mult)])
        # Symmetric fields: one half of each diagonal receiver suffices.
        keep=coords[:,0]>=coords[:,1]
        coords=coords[keep]
        cell=1
        coord=root_side
        base_boxes=pref.copy()
        tail_boxes=tail.copy()
        base_boxes[:,:4]*=level
        tail_boxes[:,:4]*=level
        scores=np.zeros(len(coords),np.int64)
        # Limit peak memory for the high-resolution pass.
        block=max(16,4000000//(4*n))
        for start in range(0,len(coords),block):
            stop=min(start+block,len(coords))
            pts=coords[start:stop]
            prior=projected(base_boxes,pts,cell,coord,n)
            capsum=sum(int(b-a)*int(z) for a,b,_,_,z in tail_boxes)
            assert 2*n*(capsum+coord)<2**63 and ceil(F(capsum,coord))<2**31
            upper=prior.astype(np.int64)+incoming(tail_boxes,pts,coord,n)
            assert 4*n*int(upper.max())**2<2**63
            scores[start:stop]=(upper**2).sum(axis=1)
        unit=D/(2*n*runits**2)
        safe=scores<ceil((1-error)/unit)
        if np.any(safe):
            worst=max(worst,int(scores[safe].max())*unit+error)
        stages.append(dict(subdivision=level,angles=n,checked=len(safe),left=int((~safe).sum()),
                           upper=str(int(scores.max())*unit+error)))
        print('cover',level,n,len(coords),int((~safe).sum()),float(int(scores.max())*unit+error),flush=True)
        if safe.all():
            break
        coords=coords[~safe]
    return dict(passed=stages[-1]['left']==0,mass=str(mass),prefix=str(prefix),
                suffix=str(mass-prefix),net=str(mass-baseline),capacity=str(cap),
                suffix_scale=str(discount),clock_error=str(error),covered_peak=str(worst),stages=stages)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threads",type=int,default=4)
    args=parser.parse_args()
    data=json.loads((HERE/"triangle_input.json").read_text())
    record=json.loads((HERE/"triangle_record.json").read_text())
    result=check(data,record,args.threads)
    assert result==record and result["passed"] and F(result["covered_peak"])<1
    assert F(result["mass"])==F(4961450257192368217,3200000000000000000)>F("1.55045")
    print("Triangle replay passed. Exact mass",result["mass"],"target 1.55045")
