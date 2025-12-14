#Prompt user for their name and store as variable
 
sName = input("what is your name?")
 
#Prompt user for test scores
 
fTest1 = float (input("Test 1: "))
fTest2 = float (input("Test 2: "))
fTest3 = float (input("Test 3: "))
fTest4 = float (input("Test 4: "))
 
#Should lowest grade be dropped?
 
sDrop = input("Do you want to drop a grade? Y or N")
 
#Input validation for test scores
 
if fTest1 < 0 or fTest2 < 0 or fTest3 < 0 or fTest4 < 0:
    print("Test score must be greater than 0")
    exit()
 
#Verifies if the user inputted a Y or N
 
if sDrop not in["Y" , "N"]:
    print("Please enter Y or N")
    exit()
 
#calculate the lowest test score to be dropped
 
if sDrop == "Y":
    if fTest1 <= fTest2 and fTest1 <= fTest3 and fTest1 <= fTest4:
        fAverage = (fTest2 +fTest3 +fTest4)/3
 
    elif fTest2 <= fTest1 and fTest2 <= fTest3 and fTest2 <= fTest4:
        fAverage = (fTest1 +fTest3 +fTest4)/3
 
    elif fTest3 <= fTest1 and fTest3 <= fTest2 and fTest3 <= fTest4:
        fAverage = (fTest1 + fTest2 + fTest4)/3
 
    else:
        fAverage = (fTest1 +fTest2 +fTest3)/3
 
else:
    fAverage = (fTest1 + fTest2 + fTest3 +fTest4)/4
#changes to float
fAverage = float(format(fAverage, '.1f'))
 
#calculate letter grade to be displayed
 
if fAverage >= 97.0:
    sGrade = "A+"
elif fAverage >= 94.0 and fAverage <= 96.9:
    sGrade = "A"
elif fAverage >= 90.0 and fAverage <= 93.9:
    sGrade = "A-"
elif fAverage >= 87.0 and fAverage <= 89.9:
    sGrade = "B+"
elif fAverage >= 84.0 and fAverage <= 86.9:
    sGrade = "B"
elif fAverage >= 80.0 and fAverage <= 83.9:
    sGrade = "B-"
elif fAverage >= 77.0 and fAverage <= 79.9:
    sGrade = "C+"
elif fAverage >= 74.0 and fAverage <= 76.9:
    sGrade = "C"
elif fAverage >= 70.0 and fAverage <= 73.9:
    sGrade = "C-"
elif fAverage >= 67.0 and fAverage <= 69.9:
    sGrade = "D+"
elif fAverage >= 64.0 and fAverage <= 66.9:
    sGrade = "D"
elif fAverage >= 60.0 and fAverage <= 63.9:
    sGrade = "D-"
else:
    sGrade = "F"
#print name and average
print(f'{sName} test average is {fAverage}')
 
print(f'Letter grade for the test is: {sGrade}')
