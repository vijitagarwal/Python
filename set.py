s={1,2,3,4,5,6}
print(s)
s.add(3)#addding one item at a time
print(s)
s.update([10,30,400],{56,77},["geeks",45,46])
print(s)
s.discard(77) #removes if exists, does nothing if doesn't exist
s.remove(6) #removes if exists, throws ERROR if doesn't exist
print(s)
print(len(s))
print(10 in s)
print(100 in s)
print("\n\n")

a={} #this is a dict
b=set() #this is aset
print(type(a))
print(type(b))
a={19,20,30}
print(a)
a.clear()
print(a)
del a
print("\n\n")

m={10,20,30}
n={30,40,50}
print(m|n) #Union print(m.union(n))
print(m&n) #Intersection print(m.intersection(n))
print(m.isdisjoint(n)) #True if no common elements
print(m<=n) #True if N is superset  print(m.issubset(n))
print(m<n) #True if N is proper superset of m
print(m>n) #True if N is proper subset 
print(m>=n) #True if N is  subset print(m.issuperset(n))


