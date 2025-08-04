Age=int(input(print('How old are you')))
if age>=18:
    if age>=50:
        print('you go to the ground floor')
    else:
        print('you go to the first floor')
elif age<=0:
    print('check your age are correct or not')
else:
    print('you are not eligible to vote')
    
