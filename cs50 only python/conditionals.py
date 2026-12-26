# Here we will be practising conditonals statements and code 

def main():
    X=float(input("Pick an random number for X : "))
    Y=float(input("Pick an random number for Y : "))
    compare(X,Y)    # Lets you just compare values
    score()           # Gvies your grade based on your percent points 

def compare(X,Y):
    if X<Y :
        print (f"{X} is less than {Y}")

    elif X>Y :
        print (f"{X} is greater than {Y}")

    elif X==Y :
        print (f"{X} is equal to {Y}")


def score():
    score=float(input("Enter your score to see your grade : "))
    if 80 <= score :
        print ("You got an A")

    elif 60 <= score :
        print ("You got a B")

    elif 40 <= score :
        print ("You got a C")

    elif 20 <= score :
        print ("You got a D")

    else :
        print ("You got an F")
    

main()