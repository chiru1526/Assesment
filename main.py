
x=int(input("Enter a number: "))
print("Now guess the number-")
a=1
y=0
while y<=5 and a<=5:
    z=int(input("Guess the number: "))
    if z==x:
        print("Correct")
        break
    else:
        print("Try again")
    y=y+1
    a=a+1
print("NO MORE CHANCES")
