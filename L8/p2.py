#wapp to perform set operations
python = {"neha", "amit", "ravi"}

aptitude = {"neha","sumit","pooja" ,"namit"}

#union
r1 =python |aptitude
print(r1)
r2 = python.union(aptitude)
print(r2)

#intersection
r3 =python & aptitude
print(r3)
r4 =python.intersection(aptitude)
print(r4)

#difference
r5 =python - aptitude
print(r5)
r6 =python.difference(aptitude)
print(r6)

#difference
r7 =aptitude - python
print(r7)
r8 = aptitude.difference(python)
print(r8)





