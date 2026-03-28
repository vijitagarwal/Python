x = 5
print(x)
y=10

#swap
x,y=y,x
print("x=",x,"y=",y)

#concatenation
z="gfg"
a="pyhon"
print(a+z)

#id function
print(id(a)) #memory location of a is printed
print(id(y))
m=10 
n=10
print(id(m))
print(id(n)) #saame object = same id
print(m is n) #prints true cuz same object
print (x is y)#prinst false cuz different object

#type function
a=45
b=10.2
c="a" #this is also a string, NOT CHAR  
d=True
e=2+4j
f="gfg"
g=[10,20,30]
h=(10,20,30)
i={10,20,30}
j={a:10,b:"gfg"}
k=None
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))
print(type(j))
print(type(k))