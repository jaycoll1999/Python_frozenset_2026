#frozenset
f1=(10,20,30,30.30,"Valentines Week",10+20j)
print(f1)
f2=frozenset(f1)
print(type(f2))

f3=[10,10.10,"Hug Day",10+10j]
f4=frozenset(f3)
print(f4)
print(type(f4))