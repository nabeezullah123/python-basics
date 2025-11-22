# list = [1,2,3,4,5]
# # sq = []
# # for i in list:
# #     sq.append(i**2)
# #     print(sq)
#
# sq2 = [i**2 for i in list]
# print(sq2)
#
# name = [ ]
# for letter in  'Nabeez':
#     name.append(letter)
#     print(name)
#
#
# name2 = [letter for letter in  'Nabeez Ullah']
# print(name2)
#
#
#
#
# even = [x for x in range(0,10) if x%2==0]
# print(even)


# a =[1,2,3]
# b = [1,2,3]
# for x in a:
#     for y in b:
#      print(f'{x*y}')
#
#
#
# my =  [x*y for x in a for y in b  if x*y!=2]
# print(my)


a=[['a','b'],['c','d']]
b = []
for letter in a:
    if 'c'  not  in letter:
     b.append(letter)
    else:
        b.append('letter is skippe')
print(b)

d= []
s = [letter if letter == 'c' else 'letter is skipped' for letter in a]
print(s)


