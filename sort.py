import random 
x=[]
y=0
for i in range(0,100):
    x.append(random.randint(0,1000000))
z = x.copy()    
for i in range(len(x)-1):
    for i1 in range(len(x)-1-i):
        if x[i1] < x[i1+1]:
            x[i1], x[i1+1] = x[i1+1], x[i1]
            y +=1    
    print('Отсортированный список сортировкой пузырьком:' ,x)        
print('Количество сравнений в списке:' ,y)    
a=0
b=0 
while b < len(x) - 1:
    m = b
    c= b + 1
    while c < len(z):
        if z[c] > z[m]:
            m=c
        c+= 1
    a += 1
    z[b], z[m] = z[m], z[b]
    b +=1
    print('Отсортированный список сортировкой выбором:',z)
print('Количество сравнений в списке:',a) 
