# implicit typecasting
s=4
t=4.5
u=s+t
print(u)

s=True
t=False
print(s+t)

#explicit
c='6'
print(ord(c)) #integer to aschii value
print(oct(45))
print(hex(45))

x='hello'
print(tuple(x))
print(set(x))
print(list(x))

t = (('a',1),('b',2),('c',3))
print("to complex: " ,complex(1,2))
print("to dictionary: ",dict(t))
a=1
print("to string: ",str(a))