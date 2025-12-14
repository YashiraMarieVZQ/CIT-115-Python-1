import math
 
# ----------------------------
# Input function with validation
# ----------------------------
def getFloatInput(sPrompt):
    """
    Receives a string prompt and returns a validated, positive, non-zero float.
    Keeps prompting until valid. (Rubric requirement)
    """
    while True:
        try:
            sInput = input(sPrompt + ": ")
            fValue = float(sInput)
            if fValue <= 0:
                print("Error: please enter a value above 0.")
            else:
                return fValue
        except ValueError:
            print("Error: please enter a numeric value.")
 
# ----------------------------
# Calculation functions
# ----------------------------
def getGallonsOfPaint(fSquare_Feet_Wall, fFeet_P_Gallon_Paint):
    """
    Returns an int: gallons needed (rounded up). You can only buy whole gallons.
    """
    iGallons = math.ceil(fSquare_Feet_Wall / fFeet_P_Gallon_Paint)
    return iGallons
 
def getLaborHours(fLabor_Hours_P_Gallon, iGallons):
    """
    Returns float: total labor hours = hours per gallon * total gallons.
    """
    fTotalHours = fLabor_Hours_P_Gallon * iGallons
    return fTotalHours
 
def getLaborCost(fTotal_Labor_Hours, fPainting_Hourly_Charge):
    """
    Returns float: labor cost = total labor hours * hourly charge.
    """
    fLaborCost = fTotal_Labor_Hours * fPainting_Hourly_Charge
    return fLaborCost
 
def getPaintCost(iGallons, fPaint_Price):
    """
    Returns float: paint cost = gallons * price per gallon.
    """
    fPaintCost = iGallons * fPaint_Price
    return fPaintCost
 
def getSalesTax(sState_of_job):
    """
    Returns float: tax rate for the given state abbreviation (uppercase, e.g., MA).
    """
    sState = sState_of_job.strip().upper()
    if sState == "MA":
        return 0.0625
    elif sState == "CT":
        return 0.06
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return 0.0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0.0
 
# ----------------------------
# Output function
# ----------------------------
def showCostEstimate(
    iGallons,
    fTotal_Labor_Hours,
    fPaintCost,
    fLaborCost,
    fTaxRate,
    sCustomer_LastName
):
    """
    Prints the cost estimate and writes the same output to <LastName>_PaintJobOutput.txt.
    Returns nothing. (Rubric requirement)
    """
    fSubtotal = fPaintCost + fLaborCost
    fTaxAmount = fSubtotal * fTaxRate
    fTotalCost = fSubtotal + fTaxAmount
 
    # Screen output formatted per sample
    print("Gallons of paint:")
    print(iGallons)
    print("Hours of labor:")
    print(f"{fTotal_Labor_Hours:,.1f}")
    print(f"Paint charges: ${fPaintCost:,.2f}")
    print(f"Labor charges: ${fLaborCost:,.2f}")
    print(f"Tax: ${fTaxAmount:,.2f}")
    print(f"Total cost: ${fTotalCost:,.2f}")
 
    # File output
    sFileName = f"{sCustomer_LastName}_PaintJobOutput.txt"
    with open(sFileName, "w", encoding="utf-8") as file:
        file.write("Gallons of paint:\n")
        file.write(f"{iGallons}\n")
        file.write("Hours of labor:\n")
        file.write(f"{fTotal_Labor_Hours:,.1f}\n")
        file.write(f"Paint charges: ${fPaintCost:,.2f}\n")
        file.write(f"Labor charges: ${fLaborCost:,.2f}\n")
        file.write(f"Tax: ${fTaxAmount:,.2f}\n")
        file.write(f"Total cost: ${fTotalCost:,.2f}\n")
 
    print(f"File: {sFileName} was created.")
 
# ----------------------------
# Program driver
# ----------------------------
def main():
    # Prompts (rubric asks for these exact categories)
    fSquare_Feet_Wall     = getFloatInput("Enter wall space in square feet")
    fPaint_Price          = getFloatInput("Enter paint price per gallon")
    fFeet_P_Gallon_Paint  = getFloatInput("Enter feet per gallon")
    fLabor_Hours_P_Gallon = getFloatInput("How many labor hours per gallon")
    fPainting_Hourly_Charge = getFloatInput("Labor charge per hour")
 
    sState_of_job         = input("State job is in (e.g., MA): ").strip()
    sCustomer_LastName    = input("Customer Last Name: ").strip()
 
    # Calculations using functions only (no globals)
    iGallons              = getGallonsOfPaint(fSquare_Feet_Wall, fFeet_P_Gallon_Paint)
    fTotal_Labor_Hours    = getLaborHours(fLabor_Hours_P_Gallon, iGallons)
    fLaborCost            = getLaborCost(fTotal_Labor_Hours, fPainting_Hourly_Charge)
    fPaintCost            = getPaintCost(iGallons, fPaint_Price)
    fTaxRate              = getSalesTax(sState_of_job)
 
    # Output
    showCostEstimate(
        iGallons,
        fTotal_Labor_Hours,
        fPaintCost,
        fLaborCost,
        fTaxRate,
        sCustomer_LastName
    )
 
if __name__ == "__main__":
    main()
