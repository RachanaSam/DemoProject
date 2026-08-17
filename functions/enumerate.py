#enumerate() - used to obtain index and value together
"""
S=['A','B','C']
ind=0
for i in S:
    print(ind,i)
    ind=+ind+1
 """
S=['A','B','C']
for i in enumerate(S):
    print(i)
