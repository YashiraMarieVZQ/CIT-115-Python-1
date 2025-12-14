#Declare Named Constants for Gravity Factors
fMERCURY = 0.38
fVENUS = 0.91
fMOON = 0.165
fMARS = 0.38
fJUPITER = 2.34
fSATURN = 0.93
fURANUS = 0.92
fNEPTUNE = 1.12
fPLUTO = 0.066

#Prompt User for Name and Weight
sName = input ("Enter your name: ")
fEarthWeight = float(input("Enter your Earth Weight: "))

#Calculate the weight of on each planet
fMercuryWeight = fMERCURY * fEarthWeight
fVenusWeight = fVENUS * fEarthWeight
fMoonWeight = fMOON * fEarthWeight
fMarsWeight = fMARS * fEarthWeight
fJupiterWeight =  fJUPITER * fEarthWeight
fSaturnWeight = fSATURN * fEarthWeight
fUranusWeight = fURANUS * fEarthWeight
fNeptuneWeight = fNEPTUNE * fEarthWeight
fPlutoWeight = fPLUTO * fEarthWeight
#Output Name and Weights

print("Hello",sName + "here are your weights on the Solar System's Planet")
print(f"{"Weight on Mercury":<25} {fMercuryWeight:>10,.2f}")
print(f"{"Weight on Venus":<25} {fVenusWeight:>10,.2f}")
print(f"{"Weight on Moon":<25} {fMoonWeight:>10,.2f}")
print(f"{"Weight on Mars":<25} {fMarsWeight:>10,.2f}")
print(f"{"Weigh on Jupiter":<25} {fJupiterWeight:>10,.2f}")
print(f"{"Weigh on Saturn":<25} {fSaturnWeight:>10,.2f}")
print(f"{"Weigh on Uranus":<25} {fUranusWeight:>10,.2f}")
print(f"{"Weigh on Neptune":<25} {fNeptuneWeight:>10,.2f}")
print(f"{"Weigh on Pluto":<25} {fPlutoWeight:>10,.2f}")
