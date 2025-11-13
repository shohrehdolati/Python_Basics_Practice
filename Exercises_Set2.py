#Ex1
'''
a=int(input('enter a Number:'))
for i in range(1,a):
    print(i)
'''
#Ex2
'''
b=int(input('enter a Number:'))
for i in range(1,b):
    if b%i==0:
        print(i)
'''
#Ex3
'''
c=int(input('enter a Number:'))
if c<=1:
    print('c is not a prime number')
else:
    for i in range(2,c):
        if c%i==0:
            print('c is not a prime number')
            break
    else:
        print('c is a prime number')
'''
#Ex4
'''
d=int(input('enter a Number:'))
for i in range(1,d):
    if i%2==0:
        print(i)
'''
#Ex5
'''
e=int(input('enter a Number:'))
for j in range(2,e):
    for i in range (2,j):
        if j%i==0:
            break
    else:
        print(j)
'''
#Ex6
'''
f=int(input('enter a Number:'))
for i in range(10,f):
 if i%2==0 and i<100:
     print(i)
'''
#Ex7
'''
g=int(input('enter a Number:'))
h=int(input('enter a Number:'))
for i in range(1,min(g,h)):
 if g%i==0 and h%i==0:
     print(i)
'''
#Ex8
'''
a=int(input('enter a Number:'))
b=int(input('enter a Number:'))
c=input('choose even or odd:')
if c=='even':
    for i in range(a+1,b):
        if i%2==0:
            print(i)
elif c=='odd':
    for i in range(a+1,b):
        if i%2!=0:
            print(i)
else:
    print('error')
'''
#Ex9
'''
numbers=[]
for i in range(1000):
    n=int(input('enter a number(for end enter number 0):'))
    if n==0:
        break
    numbers.append(n)
print("sum:",sum(numbers))
print("max:",max(numbers))
'''
#Ex10
'''
n=int(input('enter a number in decimal:'))
a=0
b=1
while n>0:
    c=n%2
    a=a+c*b
    n=n//2
    b=b*10
print(a)
'''
