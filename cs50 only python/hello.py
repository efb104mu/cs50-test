name = input ("whats your name? ").strip().title() #enter users name , strips , captilizes it
first, last = name.split()


age = input ("Please enter your age ").strip() #enter users age , strips extra spaces


print(f"hello, {first}! You are {age}yrs old") #gives users name and age 

