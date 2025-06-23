

def calculatePersonalLoanEmi():  # method declaration means keyword 'def', methodName, methodParameters, colon character
    principalAmount = 150000  # within method, method definition or implementation- based on business functionality
    emiAmount = ((principalAmount * loanInterestRate[0]) / 100) + (principalAmount * 0.03)
    return emiAmount
print('EMI - for personalLoan : ', calculatePersonalLoanEmi())