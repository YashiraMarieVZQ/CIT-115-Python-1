#print out your name
print("Your name temperature converter")
#Ask user for both temp and scale

fTemp = float(input("Enter a Temparature"))

sScale = input("Is the temp F or C")

#Use IF statement to determine what scale was entered

if sScale == 'F' or sScale == 'f':
    if fTemp <= 212:
        print(f"The Celsius equivalent is  { (5.0/9) * (fTemp - 32):.1f}")
    elif fTemp > 212:
            print("Tempt cannot be greater than 212")

elif sScale == 'C' or sScale == 'c':
    if fTemp <= 100:
        print(f" The Farenheight equivalent is {((9.0/5.0) * fTemp) + 32:.1f}")
    elif fTemp > 100:
            print("Tempt cannot be greater than 100")

else:
    print("You must enter f or c")
    
