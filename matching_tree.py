import sys
from main import match

def format_regex(r):
    k=r[0]
    if k=="eps": return "ε"
    if k=="char": return r[1]
    if k=="union": return f"({format_regex(r[1])}|{format_regex(r[2])})"
    if k=="concat": return f"({format_regex(r[1])}{format_regex(r[2])})"
    return f"({format_regex(r[1])})*"

def trace_match(r,word):
    nodes=[]
    stack=[]
    def profiler(frame,event,arg):
        if frame.f_code is not match.__code__: return
        if event=="call":
            if len(nodes)>=200: raise ValueError("Matching tree is too large")
            node={"id":len(nodes),"parent":stack[-1] if stack else None,
                  "depth":len(stack),"regex":frame.f_locals["expressions"],
                  "word":frame.f_locals["s"],"result":None}
            nodes.append(node)
            stack.append(node["id"])
        elif event=="return" and stack:
            nodes[stack.pop()]["result"]=arg
    previous=sys.getprofile()
    sys.setprofile(profiler)
    try:
        accepted=match([r],word)
    finally:
        sys.setprofile(previous)
    return nodes,accepted

def draw_tree(canvas,nodes):
    canvas.delete("all")
    levels={}
    for node in nodes: levels.setdefault(node["depth"],[]).append(node)
    width=max(900,max(len(level) for level in levels.values())*240)
    height=(max(levels)+1)*145+70
    positions={}
    for depth,level in levels.items():
        for i,node in enumerate(level):
            positions[node["id"]]=(width*(i+1)/(len(level)+1),65+depth*145)
    for node in nodes:
        if node["parent"] is not None:
            x1,y1=positions[node["parent"]]
            x2,y2=positions[node["id"]]
            canvas.create_line(x1,y1+45,x2,y2-45,arrow="last",fill="#83998A",width=2)
    for node in nodes:
        x,y=positions[node["id"]]
        color="#DCEAD7" if node["result"] else "#F3DDDA"
        canvas.create_rectangle(x-110,y-45,x+110,y+45,fill=color,outline="#183E35",width=2)
        expressions=" | ".join(format_regex(r) for r in node["regex"])
        if len(expressions)>30: expressions=expressions[:27]+"..."
        word=node["word"] or "ε"
        if len(word)>20: word=word[:17]+"..."
        canvas.create_text(x,y-20,text=f"Regex: {expressions}",fill="#183E35",font=("Consolas",10))
        canvas.create_text(x,y,text=f"String: {word}",fill="#183E35",font=("Consolas",10))
        canvas.create_text(x,y+23,text="TRUE" if node["result"] else "FALSE",fill="#28734D" if node["result"] else "#B84A4A",font=("Segoe UI",11,"bold"))
    canvas.configure(scrollregion=(0,0,width,height))
