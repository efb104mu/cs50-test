# This does the same function as the calc.py . this file is only to test the senario 
# of place commas in between digits for easy reading . We'll be using formatted strings to do it 



X= int(input(" Please enter X value = ")) #Takes the input and converts into integer
Y= int(input(" Please enter Y value = "))

Z=(X+Y)

print(f"{Z:,}")