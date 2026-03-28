d={'a':"Aello",'b':"bello",'c':"cello",'d':"dello"}
print(d['a'])
d['e']="eello"
d['d']="wello"
print(d)
print(d.get('b')) #won't throw error if key doesn't exist
# print(d['f']) #will trow error if key doesn't exit
print(d.get('f')) #throws None when key doesn't exist

print(d.get('f','Illa')) #message we want when key doesn't exist
print(d)

print(len(d))
print(d.pop('a')) #removes and returns removed
del d['d'] #just removes that item

print(d.popitem())#removes last added item and returns it
print(d)