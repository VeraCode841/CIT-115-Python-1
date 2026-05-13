#Name: Veronica Botyan
#Assignment: Compound Interest
#Reflection: The part that I liked the most was typing all of the inputs and conversions.
#   I struggled with the formatting. Also, for some reason it was hard for me too figure out how to type out the formula.
#   The "()" symbols were very important because it told Python how to exactly read the formula. It basically follows the PEMDAS order from standard math. 
#   Share exactly 3 things you learned on this assignment
#   1. I learned how to convert inputs into float.
#   2. I learned how to insert the formula in Python style.
#   3. I also learned how to properly compute a program that uses arithmetics.


fPrincipalVB = float(input("Enter your starting principal: "))

fRateVB = float(input("Enter the annual interest rate: "))/100

iCompoundingVB = float(input("How many times per year will the interest be compounded? "))

fYearsVB = int(input("For how many years will the account earn interest? "))

FV = fPrincipalVB * (1 + fRateVB / iCompoundingVB)**(iCompoundingVB * fYearsVB)

print("At the end of",fYearsVB,"you will have $", format(FV,",.2f"))



