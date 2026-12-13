from main import epsilon, symbol, union, concat, star, match
a,b=symbol("a"),symbol("b")
r=concat(star(union(concat(a,b),a)),concat(a,concat(b,a)))
tests=[
    (r,"abaaba",True),(r,"aba",True),(r,"aaba",True),
    (r,"ab",False),(r,"",False),(epsilon(),"",True),
    (epsilon(),"a",False),(union(a,b),"b",True),
    (concat(a,b),"ab",True),(star(a),"",True),
    (star(a),"aaa",True),(star(a),"ab",False),
    (star(epsilon()),"",True),(star(epsilon()),"a",False),
    (concat(star(union(epsilon(),a)),b),"aaab",True)
]
for i,(r,s,expected) in enumerate(tests,1):
    actual=match([r],s)
    assert actual==expected,(i,s,actual,expected)
    print(f"Test {i}: {s!r} -> {actual} PASS")
print(f"\nAll {len(tests)} tests passed.")
