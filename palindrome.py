name=input('What is your name')
if name == name[::-1]:
    print('This is palindrome')
else:
    print('This is not palindrome')
    
#using for loop
name_r=''
for k in name:
    name_r=k+name_r
if name_r==name:
     print('This is palindrome')
else:
    print('This is not palindrome')
    
#using While loop
i=0
j=len(name)-1
p='true'
while (j>=i):
    if name[i]== name[j]:
        i+=1
        j-=1
        p='true'
    else:
        p='false'
        break
if p=="true":
    print("This is palindrome")
else:
    print('This is not palindrome')
