#largest of three number ???
a=int(input(" ENTER A FIRST NUMBER "))
b=int(input(" ENTER A SECOND NUMBER "))
c=int(input(" ENTER A THIRD NUMBER "))
if a==b and b==c:
    print(" ALL NUMBERS ARE EQUALL")
elif a>b and a>b and a>c:
    print(f" { a } is grater then  { b} or{c}")
elif b>a and b>c:
    print(f" { b } is grater then { a} or { c}")

else:
    print(f" { c } is garter then {a} or {b}")
