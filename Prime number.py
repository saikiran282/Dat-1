# using for
num=int(input("num"))
if num<=1:
     print(" not prime number")
     for i in range(2,num-1):
         print(num-1)
         if num%i==0:
             print(" not prime number")
             break
         elif i==num-1:
             print('prime number')



#using while
l=2
if num<=1:
     print(" not prime number")
     while l<=num-1:
         if num%l==0:
             print('not prime')
             break
         else:
             l+=1
     if l==num:
        print('prime')

