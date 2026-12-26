#updating this float.py according to main function and all 


def main():
    X= int(input("Pick a value for X : "))
    Y= int(input("Pick a value for Y : "))
    Z= (add(X,Y))
    print (f"First X added to Y is {Z}")
    print (f"Now {Z} sqaured itself is",square(Z))

def add(X,Y):
    return (X + Y)

def square(Z):
    return (Z*Z)

main()



