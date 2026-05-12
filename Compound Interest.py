# Dorean Neron #
# Assignment: Coumpound Interest #
# I liked the sense on satisfaction I felt after fianlly getting the correct answer back at me after previous failures #
# I struggled with putting the interest in the percentage form #
# Three things I learned:
# 1: I learned that sometimes there is a workaround to something that you are trying in order to make it work #
# 2: I learned how to put multiple variables in an f string to make the code look cleaner #
# 3: I learned that sometimes when coding, it helps to walk away then come back if you are stuck on something #



#User input#
fPVDDN = float(input('Enter the starting principal: '))
interest = float(input('Enter your interest rate: '))
iMDDN = int(input('How many times per year is the interest compounded? '))
iTDDN = int(input('How many years will the account earn interest? '))

#Calculations#
fRDDN = interest / 100
fFVDDN = fPVDDN * (1 + fRDDN / iMDDN)**(iMDDN*iTDDN)

#Output#
print(f'At the end of {iTDDN} years you will have ${fFVDDN:,.2f}')
