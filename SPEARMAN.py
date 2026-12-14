import pandas as pd
import matplotlib.pyplot as plt
R1=[]
R2=[]
X=[]
d=[]
d2=[]
Ed2=0
n=int(input("Enter the number of terms: "))
for i in range(n):
    e1=int(input("Enter the rank: "))
    e2=int(input("Enter the value: "))
    R1.append(e1)
    X.append(e2)
R2=pd.Series(X).rank(ascending=False, method='average').tolist()
for k in range(n):
    e3=R1[k]-R2[k]
    e4=e3**2
    d.append(e3)
    d2.append(e4)
    Ed2+=e4
print(R1)
print(Ed2)
print(R2)
print(X)
print(d)
print(d2)
counts = {}
for num in X:
    counts[num] = counts.get(num, 0) + 1
print(counts)
vl = list(list(zip(*counts.items()))[1])
print(vl)
CF=[]
for j in vl:
    if j>1:
        cf=(((j**3)-j))/12
        CF.append(cf)
print(CF)
a=((6*Ed2)+sum(CF))
b=((n**3)-(n))
Rho = 1 - (a/b)
print("The Spearman's Rank Correlation is: " ,Rho)
plt.scatter(R1, R2, color='blue')
plt.show()

            
            
        
    
            
