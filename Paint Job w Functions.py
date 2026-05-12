# Dorean Neron #
# Assignment: Paint Job w Functions #
# I struggled with finding a way for getFloatInput to recognize non-numeric values. I also did not realize that I had to look into chapter 6 to find file creation until it was too late #
# 1: One reason to code functions is that it makes it easier to test segments of code #
# 2: Another reason is to segment the code itself into each specific use so that one part of the code may not affect other parts of the code without me wanting them to interact #

#program logic#
import math

def main():
    fFeetOfWall = getFloatInput("Enter wall space in square feet: ")
    fPaintPrice = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallon = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallon = getFloatInput("How many labor hours per gallon: ")
    fLaborChargePerHour = getFloatInput("Labor charge per hour: ")
    
    # User Info #
    sState = input("State the job is in: ")
    sLastName = input("Customer last name: ")

    #Results#
    iGallonsOfPaint = getGallonsOfPaint(fFeetOfWall, fFeetPerGallon)
    fLaborHours = getLaborHours(fLaborHoursPerGallon, iGallonsOfPaint)
    fLaborCost = getLaborCost(fLaborChargePerHour, fLaborHours)
    fPaintCost = getPaintCost(fPaintPrice, iGallonsOfPaint)
    fSalesTax = getSalesTax(sState, fLaborCost, fPaintCost)
    #Print Results#
    print(f'Gallons of paint: {iGallonsOfPaint}')
    print(f'Hours of labor: {fLaborHours}')
    print(f'Labor charges: ${fLaborCost:,.2f}')
    print(f'Paint charges: ${fPaintCost:,.2f}')
    print(f'Tax: ${fSalesTax:,.2f}')
    fTotalCost = fLaborCost + fPaintCost + fSalesTax
    print(f'Total cost: ${fTotalCost:,.2f}')
    


#getFloatInput#
def getFloatInput(prompt):
    stringInput = input(prompt)
    floatInput = float(stringInput)
    while floatInput <= 0:
        print ("Input must be a positive numeric value")
        stringInput = float(input(prompt))
    
    return floatInput

#Result Functions#
def getGallonsOfPaint(feetOfWall, feetPerGallon):
    result = feetOfWall / feetPerGallon
    roundedResult = math.ceil(result)
    int(roundedResult)
    
    return roundedResult

def getLaborHours(laborHours, totalGallons):
    result = laborHours * totalGallons

    return result

def getLaborCost(laborPerHour, laborHours):
    result = laborPerHour * laborHours

    return result

def getPaintCost(paintPrice, totalGallons):
    result = paintPrice * totalGallons

    return result

def getSalesTax(stateInput, laborCost, paintCost):
    preTaxTotal = laborCost + paintCost
    
    if stateInput == "ct" or stateInput == "CT":
        rate = 0.06
    elif stateInput == "ma" or stateInput == "MA":
        rate = 0.0625
    elif stateInput == "me" or stateInput == "ME":
        rate = 0.085
    elif stateInput == "nh" or stateInput == "NH":
        rate = 0.0
    elif stateInput == "ri" or stateInput == "RI":
        rate = 0.07
    elif stateInput == "vt" or stateInput == "VT":
        rate = 0.06
    else:
        rate = 0.0

    taxTotal = preTaxTotal * rate
    return taxTotal

#Call Main#
main()
