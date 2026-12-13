# Walther (2026), Section 4, Figures 4 and 6
def epsilon(): return ("eps",)
def symbol(c): return ("char", c)
def union(a,b): return ("union",a,b)
def concat(a,b): return ("concat",a,b)
def star(a): return ("star",a)

def dagger(r,c):
    k=r[0]
    if k=="eps": return []
    if k=="char": return [epsilon()] if r[1]==c else []
    if k=="union": return dagger(r[1],c)+dagger(r[2],c)
    if k=="star": return [concat(x,r) for x in dagger(r[1],c)]
    a,b=r[1:]
    if a[0]=="eps": return dagger(b,c)
    if a[0]=="char": return [b] if a[1]==c else []
    if a[0]=="union": return dagger(concat(a[1],b),c)+dagger(concat(a[2],b),c)
    if a[0]=="concat": return dagger(concat(a[1],concat(a[2],b)),c)
    return dagger(b,c)+[concat(x,r) for x in dagger(a[1],c)]

def match(expressions,s):
    for r in expressions:
        k=r[0]
        if k=="eps": ok=s==""
        elif k=="char": ok=s==r[1]
        elif k=="union": ok=match([r[1],r[2]],s)
        elif k=="star": ok=not s or match([concat(x,r) for x in dagger(r[1],s[0])],s[1:])
        else:
            a,b=r[1:]
            if not s: ok=match([a],s) and match([b],s)
            elif a[0]=="eps": ok=match([b],s)
            elif a[0]=="char": ok=a[1]==s[0] and match([b],s[1:])
            elif a[0]=="union": ok=match([concat(a[1],b),concat(a[2],b)],s)
            elif a[0]=="concat": ok=match([concat(a[1],concat(a[2],b))],s)
            else: ok=match([b],s) or match([concat(x,r) for x in dagger(a[1],s[0])],s[1:])
        if ok: return True
    return False

if __name__=="__main__":
    a,b=symbol("a"),symbol("b")
    r=concat(star(union(concat(a,b),a)),concat(a,concat(b,a)))
    print("Regular Expression: (ab|a)*aba")
    print("Accepted" if match([r],input("Enter a string: ")) else "Rejected")
