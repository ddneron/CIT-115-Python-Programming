# Dorean Neron #
# Assignment: Planetary Weights #
# I liked that this assignment got me seek alternative ways to diplay this information #
# Looking back in the book I saw that there were ways to format numbers while stopping them at two decimal points using f strings #
# Three Things I Learned #
# 1: I learned that f strings can be extremely useful when trying to display information and variables at the same timie #
# 2: I learned that I should always double check my work because I missed a few parentheses and it broke the code #
# 3: I learned that I was extremely invested and interested in finishing this assignment, not just for the grade as I was enjoying it #

#Weight Values Per Planet#
fMercury = 0.38
fVenus = 0.91
fMoon = 0.165
fMars = 0.38
fJupiter = 2.34
fSaturn = 0.93
fUranus = 0.92
fNeptune = 1.12
fPluto = 0.066

#User Input#
sName = input('What is your name? ')
fWeight = float(input('What is your Earth weight? '))

#Conversion Calculations#
fMercuryValue = fWeight*fMercury
fVenusValue = fWeight*fVenus
fMoonValue = fWeight*fMoon
fMarsValue = fWeight*fMars
fJupiterValue = fWeight*fJupiter
fSaturnValue = fWeight*fSaturn
fUranusValue = fWeight*fUranus
fNeptuneValue = fWeight*fNeptune
fPlutoValue = fWeight*fPluto

#Display Data#
print(f'Hello {sName}! This is your weight across the different planets in our solar system!')
print(f' Mercury: {fMercuryValue:,.2f}')
print(f' Venus: {fVenusValue:,.2f}')
print(f' Our Moon: {fMoonValue:,.2f}')
print(f' Mars: {fMarsValue:,.2f}')
print(f' Jupiter: {fJupiterValue:,.2f}')
print(f' Saturn: {fSaturnValue:,.2f}')
print(f' Uranus: {fUranusValue:,.2f}')
print(f' Neptune: {fNeptuneValue:,.2f}')
print(f' Pluto: {fPlutoValue:,.2f}')

