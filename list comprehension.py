#list comprehension

'''a = ['codegnan', 'python', 'course']
#['CODEGNAN', 'PYTHON', 'COURSE']
b = str(a)
print(b.upper())

for i in a:
print(i.upper().end = " ")'''

#syntax
#a = [exp for var in collection/range]
'''a[i.upper() for i in a]
print(a)'''

#a = [2,3,4,5,6,8,12,13]
#[4,9,16,25,36,64,144,169]

'''a = [2,3,4,5,6,8,12,13]
b = [i*i for i in a]
print(b)'''

'''b = [i**2 for i in a]
print(b)'''

'''b = [pow(i,2) for i in a]
print(b)'''


'''a = ['vij', 'hyd', 'chennai']
# ['Vij', 'Hyd', 'Chennai']

b = [i.title() for i in a]
print(b)'''

#0-15

'''a =[i for i in range(16)]

print(a)'''

#0-15 even numbers
'''a = [i for i in range(16) if i%2 == 0]
print(a)'''
#0-15 even numbers squares
'''a = [i*i for i in range(16) if i%2 == 0]
print(a)'''
#a = [exp for var in collection/range]
'''fru = ['banana', 'kiwi', 'dragon', 'berry', 'mango', 'apple']
b = [i for i in fru if 'a' in i]
print(b)'''
#no-elif usage in list comprehension
#if-else usage in list comprehension

'''a = [i*i for i in range(0,21) if i%2 == 0]
print(a)
b = [i*5 for i in range(0,21) if i%2 != 0]
print(b)'''

'''a = [i*i if i%2 == 0 else i*5 for i in range(0,21)]
print(a)'''

'''a = [1,2,3,4,5]
b = [5,4,3,2,1]
#[6,6,6,6,6]

c = [a[i] + b[i] for i in range(len(a))]
#c = [a[i] + b[i] for i in range(len(5))]
print(c)'''
















