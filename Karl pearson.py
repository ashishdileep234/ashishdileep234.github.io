import matplotlib.pyplot as plt
X=[]
Y=[]
XY=[]
X2=[]
Y2=[]
EX=0
EY=0
EX2=0
EY2=0
EXY=0
n=int(input("Enter the number of elements: "))
for i in range(n):
    e1=int(input("Enter the X values: "))
    e2=int(input("Enter the Y values: "))
    X.append(e1)
    Y.append(e2)
    EX+=e1
    EY+=e2
Xm=EX/n #MEAN VALUES
Ym=EY/n
for k in X:
    e3=k**2
    X2.append(e3)
    EX2+=e3 #Summation of X squared
for k in Y:
    e4=k**2
    Y2.append(e4)
    EY2+=e4 #Summation of Y squared
print(X ,Y ,X2, Y2)
for k in range(n):
    v=X[k]*Y[k]
    XY.append(v)
    EXY+=XY[k] #Summation of XY
print(XY)
a=(((1/n)*EXY)-(Xm*Ym))
b=(((1/n)*EX2)-(Xm)**2)**0.5
c=(((1/n)*EY2)-(Ym)**2)**0.5
print(a,b,c)
r=a/(b*c)
print("Karl pearsons coefficent of correlation is", r)
plt.scatter(X, Y, color='red')
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()

    

    

