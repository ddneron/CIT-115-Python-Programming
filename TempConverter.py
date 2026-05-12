# Dorean Neron #
# Temp Converter #
# Something I struggled with on this assignment was making it so that both the capitalized and non-capitalized letters would be recognized. Eventually I was able to figure it out though #
# if/else is different that if/elif/else because you use the later one when you need to perform if statements on more than just the first one. In this assignment, I used if/elif/else #
# 1: I learned that in order to make an or statement within the if statement, I need to clarify the variable mentioned again. Otherwise my code would not have worked as intended #
# 2: I learned how to use if/elif/else and how useful it can be #
# 3: I learned how to convert from Celsius to Fahrenheit and vice versa. I had previously not known #

#User Input
fTempEnteredDDN = float(input('Enter a Temperature: '))
sTempTypeDDN = str(input('Enter a F if the Temp is Fahrenheit and a C if it is Celsius: '))

#Conversions#
if sTempTypeDDN == "C" or sTempTypeDDN == "c":
    if fTempEnteredDDN > 100:
        print("Temp can not be > 100")
    else:
        fFConvertedDDN = ((9.0 / 5.0) * fTempEnteredDDN) + 32
        print(f'The Fahrenheit equivalent is: {fFConvertedDDN:,.1f}')

elif sTempTypeDDN == "F" or sTempTypeDDN == "f":
    if fTempEnteredDDN > 212:
        print("Temp can not be > 212")
    else:
        fCConvertedDDN = (5.0 / 9)*(fTempEnteredDDN - 32)
        print(f'The Celsius equivalent is: {fCConvertedDDN:,.1f}')
else:
    print("Enter a F or C")
