list_1= [1,2,3,4,"a","b","c"]
list_2= [1,1,1,1,2,3,4]
sum = list_1 + list_2
print(sum)
print(list_1.pop(5))
list_1[0]="b"
list_1.extend(list_2)
print(list_1)
list_2.sort(reverse=True)
print(list_2)
print(list_2.count(1))
print(list_2.index(2))
print(max(list_2))
