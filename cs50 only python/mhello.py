#This is for to create and test my own custom Hello function using def

def hello():
    name = input ( "What is your name : ").strip().title()
    print (f"Hello ! {name}")


def age():
    age = int(input ("Please Enter Your Age : "))
    if age >= 18 :
        print ("Major nuvvu vacchi moddagudu")
    else :
        print ("Minor nuvvu dengey")    


hello()
age()