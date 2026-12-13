from functools import lru_cache

@lru_cache(maxsize=None)
def language(r,n):
    k=r[0]
    if k=="eps": return {""}
    if k=="char": return {r[1]} if n>=1 else set()
    if k=="union": return language(r[1],n)|language(r[2],n)
    if k=="concat":
        return {a+b for a in language(r[1],n) for b in language(r[2],n) if len(a+b)<=n}
    if k=="star":
        base=language(r[1],n)
        result={""}
        for _ in range(n):
            result |= {a+b for a in result for b in base if len(a+b)<=n}
        return result
    raise ValueError("Invalid expression")

def semantic_match(r,word):
    return word in language(r,len(word))
