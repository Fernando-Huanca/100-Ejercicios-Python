def fizzbuzz(n):
    if(n%3==0 and n%5==0):
        print('fizzbuzz')
    else:
        if(n%3==0):
            print('fizz')
        else:
            if(n%5==0):
                print('buzz')
            else:
                print(n)


for i in range (1,101):
    fizzbuzz(i)