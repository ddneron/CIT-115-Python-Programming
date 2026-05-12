# Dorean Neron #
# Assignment: Compound Interest With Loops #
# I had a hard time trying to figure out how to include string as something recognized in the while loops #
# 1: I learned how to apply the walrus operator for more efficiant code #
# 2: I learned how to use while loops to have recurring commands until a specification #
# 3: I'm still learning to double check spelling on variables, because I misspelt something and it broke the code #

#User Input#
while (fDepositDDN := float(input('What is the original deposit (positive value): '))) <=0:
    print('Input must be a positive numeric value')

while (fInterestRateDDN := float(input('What is the Interest Rate (positive value): '))) <=0:
    print('Input must be a positive numeric value')

while (iMonthsDDN := int(input('What is the Number of Months (positive value): '))) <=0:
    print('Input must be a positive numeric value')

while (fGoalDDN := float(input('What is the Goal Amount (can enter 0 but not negative): '))) <0:
    print('Input must be 0 or greater')

#Convert Interest#
fInterestRatePercentDDN = fInterestRateDDN / 100
fMonthlyInterestDDN = fInterestRatePercentDDN / 12

#Month Loop#
fDepositMonthDDN = fDepositDDN
M = 0
while M < iMonthsDDN:
    M += 1
    fDepositMonthDDN = (fDepositMonthDDN * fMonthlyInterestDDN) + fDepositMonthDDN
    print(f'Month {M}: Account Balance is ${fDepositMonthDDN:,.2f}')

#Goal Loop#
N = 0
while fDepositDDN < fGoalDDN:
    N += 1
    fDepositDDN = (fDepositDDN * fMonthlyInterestDDN) + fDepositDDN
print(f'It will take {N} months to reach the goal of ${fGoalDDN:,.2f}')
