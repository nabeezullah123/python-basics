def fact_fun(n):
    result=1
    for n in range(2,n+1):
        result=result*n
    return result


for i in range(1,10):
 print(i,fact_fun(i))

print('x'*22+'this is recurcive')
def rec_fun(n):
      if n<=1 :
        return 1
      else:
          a=n* rec_fun(n-1)
          return a


for i in range(1,10):
 print(i,rec_fun(i))
