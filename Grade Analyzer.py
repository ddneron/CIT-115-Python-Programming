# Dorean Neron #
# Grade Analyzer #
# I liked layering if/elif/else statements within themselves and finding ways to get the averages to work in practice #
# I struggled with finding a way to drop the lowest test score without making multiple calculations as I could not find a way to do that in the book #
# 1: I learned how to use the exit() function. Since I had not seen it in Ch. 3, I plugged it into the code to test it and it worked #
# 2: I learned that workarounds to the initial plan I had in mind can work better #
# 3: I learned how to put the letter grade structure from the book into practice #

#User Input#
sNameDDN = input('Please Enter Your Name: ')
iTest1DDN = int(input('Test 1 Grade: '))
iTest2DDN = int(input('Test 2 Grade: '))
iTest3DDN = int(input('Test 3 Grade: '))
iTest4DDN = int(input('Test 4 Grade: '))
sGradeDropDDN = input('Do you wish to drop the lowest grade? Please use Y or N: ')

#Average Score#
if sGradeDropDDN == "Y" or sGradeDropDDN == "y":
    if iTest1DDN < iTest2DDN and iTest1DDN < iTest3DDN and iTest1DDN < iTest4DDN:
        fAverageDDN = float((iTest2DDN + iTest3DDN + iTest4DDN)/3)
    elif iTest2DDN < iTest1DDN and iTest2DDN < iTest3DDN and iTest2DDN < iTest4DDN:
         fAverageDDN = float((iTest1DDN + iTest3DDN + iTest4DDN)/3)
    elif iTest3DDN < iTest1DDN and iTest3DDN < iTest2DDN and iTest3DDN < iTest4DDN:
         fAverageDDN = float((iTest1DDN + iTest2DDN + iTest4DDN)/3)
    elif iTest4DDN < iTest1DDN and iTest4DDN < iTest2DDN and iTest4DDN < iTest3DDN:
         fAverageDDN = float((iTest1DDN + iTest2DDN + iTest3DDN)/3)
    elif iTest1DDN < 0 or iTest2DDN < 0 or iTest3DDN < 0 or iTest4DDN < 0:
        print("Grade cannot be lower than 0")
        exit()
    else:
        sTestDropDDN = input('There is no lone lowest number. Please type which test you would like to drop (1, 2, 3, or 4): ')
        if sTestDropDDN == "1":
            fAverageDDN = float((iTest2DDN + iTest3DDN + iTest4DDN)/3)
        elif sTestDropDDN == "2":
            fAverageDDN = float((iTest1DDN + iTest3DDN + iTest4DDN)/3)
        elif sTestDropDDN == "3":
            fAverageDDN = float((iTest1DDN + iTest2DDN + iTest4DDN)/3)
        elif sTestDropDDN == "4":
            fAverageDDN = float((iTest1DDN + iTest2DDN + iTest3DDN)/3)
        else:
            print('Please enter a valid test number')
            exit()
elif sGradeDropDDN == "N" or sGradeDropDDN == "n":
    fAverageDDN = float((iTest1DDN + iTest2DDN + iTest3DDN + iTest4DDN)/4)
else:
    print('Enter Y or N to Drop the Lowest Grade')
    exit()

#Print Average#
print(f'{sNameDDN} test grade average: {fAverageDDN:,.1f}')

#Letter Grade Conversions#
if fAverageDDN >= 97:
    sLetterGradeDDN = "A+"
elif fAverageDDN >= 94:
    sLetterGradeDDN = "A"
elif fAverageDDN >= 90:
    sLetterGradeDDN = "A-"
elif fAverageDDN >= 87:
    aLetterGradeDDN = "B+"
elif fAverageDDN >= 84:
    sLetterGradeDDN = "B"
elif fAverageDDN >= 80:
    sLetterGradeDDN = "B-"
elif fAverageDDN >= 77:
    aLetterGradeDDN = "C+"
elif fAverageDDN >= 74:
    sLetterGradeDDN = "C"
elif fAverageDDN >= 70:
    sLetterGradeDDN = "C-"
elif fAverageDDN >= 67:
    aLetterGradeDDN = "D+"
elif fAverageDDN >= 64:
    sLetterGradeDDN = "D"
elif fAverageDDN >= 60:
    sLetterGradeDDN = "D-"
else:
    sLetterGradeDDN = "F"

#Print Letter Grade#
print(f'Letter grade for average: {sLetterGradeDDN}')
