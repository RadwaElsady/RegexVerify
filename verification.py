from itertools import product
from main import epsilon, symbol, union, concat, star, match
from semantics import semantic_match
a,b=symbol("a"),symbol("b")
expressions=[
    ("epsilon",epsilon()),("a",a),("a|b",union(a,b)),
    ("ab",concat(a,b)),("a*",star(a)),("(a|b)*",star(union(a,b))),
    ("a*b",concat(star(a),b)),("epsilon*",star(epsilon())),
    ("(epsilon|a)*",star(union(epsilon(),a))),
    ("(ab|a)*aba",concat(star(union(concat(a,b),a)),concat(a,concat(b,a))))
]
total=passed=soundness_errors=completeness_errors=0
print("REGEX CORRECTNESS ANALYSIS")
print("-"*40)
for name,r in expressions:
    errors=0
    for length in range(7):
        for chars in product("ab",repeat=length):
            word="".join(chars)
            expected=semantic_match(r,word)
            actual=match([r],word)
            total+=1
            if actual==expected: passed+=1
            else:
                errors+=1
                if actual: soundness_errors+=1
                else: completeness_errors+=1
                print("Counterexample:",name,repr(word))
    print(name,":","PASS" if errors==0 else "FAIL")
print("-"*40)
print("Total tests:",total)
print("Passed:",passed)
print("Failed:",total-passed)
print("Soundness errors:",soundness_errors)
print("Completeness errors:",completeness_errors)
print(f"Success rate: {passed/total*100:.2f}%")
print("All bounded verification tests passed." if passed==total else "Counterexamples detected.")
