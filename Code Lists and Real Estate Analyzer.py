# Dorean Neron #
# Assignment: Code Lists and Real Estate Analyzer#
# I liked working with lists themselves, it made working with each value easy since they didn't have much more distinction besides numbering them #
# I struggled with making a properly working Y/N loop and making sure string didn't break my getFloatInput function #
# A list is a dynamic object that can store multiple items of data, to be used and/or changed in the future #
# We could have used lists in the Paint Job assignment because we could have calculated multiple jobs and displayed, not only one job's numbers, but also total numbers throughout other jobs #

def main():
    #Create List#
    salesValues_list = []
    
    sLoopAgain = "y"
    while sLoopAgain == "y" or sLoopAgain == "Y":
        saleValue = getFloatInput("Enter property sales value: ")
        salesValues_list.append(saleValue)
        sLoopAgain = input("Enter Y to add another property sales value: ")

    #Sort Looped List#
    salesValues_list.sort()

    #Printing Data#
    index = 0
    valueNumber = 1
    while index < len(salesValues_list):
        print(f'Property {valueNumber}: ${salesValues_list[index]:,.2f}')
        index += 1
        valueNumber +=1

    #Min and Max#
    print(f'Minimum: ${min(salesValues_list):,.2f}')
    print(f'Maximum: ${max(salesValues_list):,.2f}')
    #Total#
    fTotal = sum(salesValues_list)
    print(f'Total: ${fTotal:,.2f}')
    #Average#
    fAverage = fTotal / len(salesValues_list)
    print(f'Average: ${fAverage:,.2f}')
    #Median#
    fMedian = getMedian(salesValues_list)
    print(f'Median: ${fMedian:,.2f}')
    #Commission#
    fCommission = fTotal * 0.03
    print(f'Commission: ${fCommission:,.2f}')
    

def getFloatInput(prompt):
    stringInput = input(prompt)
    floatInput = float(stringInput)
    while floatInput <= 0:
        stringInput = float(input(prompt))
    
    return floatInput

def getMedian(enteredList):
    totalNumber = len(enteredList)
    middleNumber = totalNumber // 2
    if totalNumber % 2 == 0:
        #Even
        otherMiddleNumber = middleNumber - 1
        median = (enteredList[middleNumber] + enteredList[otherMiddleNumber]) /  2
        return median
    else:
        #Odd#
        median = enteredList[middleNumber]
        return median

main()
