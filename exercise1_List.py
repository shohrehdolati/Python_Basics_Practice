#ex1_list
'''
NameList=['Sahar','Arya','Sam','Ava']

NameList.extend(['Lena'])
print(NameList)

NameList.remove('Arya')
print(NameList)

NameList[2]='Baran'
print(NameList)

NameList[2]='Hamid'

print(NameList)

'''

#ex2_list

thelist=['Arya','Sara','Sam','Hamid','Ava']
def classroom(stf):
 if thelist.count(stf)==0:
   print('no')
 else:
   print('yes',thelist.count(stf),stf,'is in class')

def addlist():
    a=input('name:')
    thelist.append(a)

a=int(input('number:'))
for i in range(a):
   addlist()
print(thelist)
stf=input('search:')
classroom(stf)


def delete():
    b=input('name:')
    thelist.remove(b)

b=int(input('number:'))
for j in range(b):
   delete()
print(thelist)


def edit():
    c=input('name:')
    thelist[1]='Arya'
edit()
print(thelist)



 
