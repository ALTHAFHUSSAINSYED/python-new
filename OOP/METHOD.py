'''
CONCEPT: Python Methods - Functions Inside Modules/Classes
===========================================================
ANALOGY: Think of a method like a recipe in a cookbook:
- Method declaration = Recipe name and ingredients list (def methodName(params):)
- Method definition/implementation = Step-by-step cooking instructions
- Return value = The final dish you get

A method is a function that:
1. Is defined with 'def' keyword
2. Has a name (like calculatePersonalLoanEmi)
3. Can accept parameters (inputs)
4. Has a body (implementation/logic)
5. Can return a value (output)
'''

# Method components:
# 1. def keyword - declares a function/method
# 2. methodName - identifier for the method
# 3. methodParameters - inputs (optional)
# 4. colon : - marks start of method body
# 5. method body - implementation (indented code)
# 6. return statement - output (optional)

def calculatePersonalLoanEmi():  # Method declaration: def, methodName, parameters, colon
    # Method definition/implementation - business logic inside method body
    principalAmount = 150000  # Loan amount borrowed
    # ANALOGY: Principal = Original amount you borrow from bank
    
    emiAmount = ((principalAmount * loanInterestRate[0]) / 100) + (principalAmount * 0.03)
    # Calculate EMI (Equated Monthly Installment):
    # (principal × interest rate) / 100 = interest amount
    # principal × 0.03 = 3% processing fee
    # Total EMI = interest + processing fee
    # ANALOGY: Monthly payment = interest + fees
    
    return emiAmount  # Return calculated EMI to caller
    # ANALOGY: Returning the final calculated bill
    
print('EMI - for personalLoan : ', calculatePersonalLoanEmi())  # Call method and print result
# Method call executes the code inside calculatePersonalLoanEmi() and returns emiAmount
# ANALOGY: Following recipe instructions and getting final dish