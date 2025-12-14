PV = float(input("Enter the Starting Principal:"))

R = float(input("Enter Interest Rate: "))

T = float(input("How many yeears is interest compound: "))

M = float(input("How many times per year compounding occurs: "))

rate = float(R / 100)

Future_Value = float(PV * (1 + rate  / M) ** (M * T))

print(f"At the end of {T:.0f} years you will have $ {Future_Value:.2f}")
                     






      
