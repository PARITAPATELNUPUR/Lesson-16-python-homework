try:
    age = int(input("Enter the age: "))
    c = 0
    if (age>0):
        if (age%2==0):
            c=c+1
        else:
            raise ValueError
        print("Age is even", c)
except ValueError:
    print("Age is not even")

            
    
    