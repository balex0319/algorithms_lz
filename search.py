import random
a=[]
b=[]
c=0
while len(a)<100: 
    d = random.randint(0,1000000)
    if d not in a: 
        a.append(d)
b=sorted(a)
print(b)
n=int(input('Введите искомое значение: '))
for i in range(len(b)): 
    if n == b[i]:
        print('Количество сравнений в линейном поиске: ',i)
        print('Индекс искомого значения: ', i)
low = 0
high = len(b) - 1
mid = len(b) // 2
while b[mid] != n and low <= high: 
    if n > b[mid]:
        low = mid + 1
    else:
        high = mid - 1
    c += 1
    mid = (low + high) // 2
if low > high:
    print('Введенного элемента в списке нет')
else:
    print('Количество сравнений в бинарном поиске: ', c) 
