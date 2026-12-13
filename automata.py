import math
from main import match, dagger

def alphabet(r):
    if r[0]=="char": return {r[1]}
    result=set()
    for item in r[1:]:
        if isinstance(item,tuple): result |= alphabet(item)
    return result

def build_dfa(r):
    symbols=sorted(alphabet(r))
    states=[frozenset([r])]
    transitions={}
    finals=set()
    i=0
    while i<len(states):
        if len(states)>30: raise ValueError("Too many states")
        current=states[i]
        if match(list(current),""): finals.add(i)
        for c in symbols:
            target=frozenset(x for e in current for x in dagger(e,c))
            if target not in states: states.append(target)
            transitions[i,c]=states.index(target)
        i+=1
    return states,transitions,finals

def draw_dfa(canvas,r,word=""):
    canvas.delete("all")
    canvas.configure(bg="#101820")
    states,transitions,finals=build_dfa(r)
    green,gray,white="#56CBB5","#94A6B7","#F0F5F8"
    R=28
    normal=[i for i,s in enumerate(states) if s]
    dead=[i for i,s in enumerate(states) if not s]
    width=max(750,len(normal)*160+100)
    positions={i:(100+j*160,170) for j,i in enumerate(normal)}
    for i in dead: positions[i]=(width/2,350)
    path=[0]
    active=set()
    valid=True
    for c in word:
        key=(path[-1],c)
        if key not in transitions:
            valid=False
            break
        active.add(key)
        path.append(transitions[key])
    grouped={}
    for (a,c),b in transitions.items(): grouped.setdefault((a,b),[]).append(c)
    for (a,b),chars in grouped.items():
        x1,y1=positions[a]
        x2,y2=positions[b]
        color=green if any((a,c) in active for c in chars) else gray
        text=",".join(chars)
        if a==b:
            canvas.create_line(x1-18,y1-21,x1-45,y1-85,x1+45,y1-85,x1+18,y1-21,smooth=True,arrow="last",fill=color,width=2)
            canvas.create_text(x1,y1-80,text=text,fill=color,font=("Consolas",12))
        else:
            dx,dy=x2-x1,y2-y1
            d=math.hypot(dx,dy)
            ux,uy=dx/d,dy/d
            curve=45 if (b,a) in grouped else 0
            mx,my=(x1+x2)/2-uy*curve,(y1+y2)/2+ux*curve
            canvas.create_line(x1+ux*R,y1+uy*R,mx,my,x2-ux*R,y2-uy*R,smooth=True,arrow="last",fill=color,width=2)
            canvas.create_text(mx,my-13,text=text,fill=color,font=("Consolas",12))
    for i,(x,y) in positions.items():
        color=green if i in path else gray
        fill="#23433F" if i in path else "#1D2A36"
        canvas.create_oval(x-R,y-R,x+R,y+R,fill=fill,outline=color,width=2)
        if i in finals:
            canvas.create_oval(x-R+6,y-R+6,x+R-6,y+R-6,outline=color,width=2)
        canvas.create_text(x,y,text="qd" if i in dead else f"q{i}",fill=white,font=("Segoe UI",13,"bold"))
    x,y=positions[0]
    canvas.create_line(x-75,y,x-R,y,arrow="last",fill=green,width=2)
    accepted=valid and path[-1] in finals
    path_text=" -> ".join("qd" if i in dead else f"q{i}" for i in path)
    canvas.create_text(width/2,455,text="Path: "+path_text,fill=white,font=("Consolas",12))
    canvas.create_text(width/2,495,text="ACCEPTED" if accepted else "REJECTED",fill=green if accepted else "#FF7777",font=("Segoe UI",23,"bold"))
    canvas.configure(scrollregion=(0,0,width,540))
    return path_text
