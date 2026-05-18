def NewAllowance(func):
    HRA = 20 # just make up a number
    def inner (basic, DA):
        if basic > 5000:
            NewSal = func(basic, DA)
        else:
            NewSal = func(basic, DA) + (basic * HRA/100)
        return NewSal
    return inner
            


@NewAllowance

def compensation(basic, DA):
    salary =  basic * ( 1 + DA/100)
    return salary

employee1 = compensation(5000, 8)
print('Your salary is: ', employee1)

employee2 = compensation(10000, 6)
print('Your salary is: ', employee2)  
    



