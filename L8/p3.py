#dictionary

d1 = {}
print(d1,type(d1))

d2 = {"idli":30,"wada":40,"tea":10}
print(d2)

#add
d2["dosa"] = 40
print(d2)

#update
d2["idli"] = 40
print(d2)

print(d2.get("idli"))
print(d2.get("poha"))