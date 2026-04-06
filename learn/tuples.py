#tuples are immutable. Faster than Lists

t=(10,20,30,40,"geeks",10)
print(type(t))

a=(10) #not a tuple, just int
print(type(a))

b=(20,) #now this is a tuple
print(type(b))

# b[0]=20 #this is error, mutation not allow

print(t[2])
print(t[-1])
print(t[1:3])
print(len(t))
print(t.count(10)) #no. of occurences
print(t.index(10))