
#Code: Compounding Interest Code.
#Veronica Botyan.

fDeposit = 0
fInterestRate = 0
iNumberOfMonths = 0
fGoalAmmount = -1


#Obtain deposit and make sure its numeric and positive--------
while fDeposit < 1:
    try:
        fDeposit = float(input("What is the Original Deposit? (must be positive value): "))
        if fDeposit < 1:
            print("Input must be a positive number, greater than 0.")
    except ValueError:
        print("Input must be a numeric value.")



#Obtain Interest Rate and make sure its numeric and positive-------- 
while fInterestRate < 1:
    try:
        fInterestRate = float(input("What is the Interest Rate? (must be positive value): "))
        if fInterestRate < 1:
            print("Input must be a positive number, greater than 0.")
    except ValueError:
        print("Input must be a numeric value.")

        

#Obtain number of months and make sure its numeric and positive-------
while iNumberOfMonths < 1:
    try:
        iNumberOfMonths = int(input("What is the Number of Months (must be positive value): "))
        if iNumberOfMonths < 1:
            print("Input must be a positive number, greater than 0.")
    except ValueError:
            print("Input must be a numeric value.")
            

#Obtain goal amount and make sure its either more than 0 or 0.--------
while fGoalAmmount < 0:
    try:
        fGoalAmmount = float(input("What is the Goal Amount? (can enter 0 but not negative): "))
        if fGoalAmmount < 0:
            print("Input must be a positive number or 0.")
    except ValueError:
        print("Input must be a numeric value.")
        


# Converting interest rate percentage to monthly interest rate-------

fMonthlyRateInterest = (fInterestRate/100)/12

#Account balance ammount for next loop-------

fAccountBalance = fDeposit

# Loop for calculating compunded interest per month. Also for number of months the user entered--------
for imonth in range(iNumberOfMonths):
    
    fInterestForMonth = fAccountBalance * fMonthlyRateInterest
    
    fAccountBalance += fInterestForMonth
    
    print(f"Month: {imonth + 1}   Account Balance is ${fAccountBalance:,.2f}")

#Set variables for months and account balance to predict the number of months it will take to obtain goal amount------
fAccountBalance = fDeposit

while fAccountBalance < fGoalAmmount:
    
    fInterestForMonth = fAccountBalance * fMonthlyRateInterest
    
    fAccountBalance += fInterestForMonth
    
    imonth  += 1

#Display the predicted amount of months to reach goal ammount--------
if imonth == 1:
    print(f"It will take: {imonth:,} month to reach the Goal of ${fGoalAmmount:,.2f}")

else:
    print(f"It will take: {imonth:,} months to reach the Goal of ${fGoalAmmount:,.2f}")






    
