#Veronica Botyan
#Code List Real Estate Analyzer
##I liked that this assignment helped me understand how lists work in Python
# and how useful they are for storing multiple values. 
#My favorite part as always is typing the easy print functions:)
# I struggled the most with creating functions and making sure the loops and
# input validation worked correctly. Calculating the median for both even and
# odd numbered lists was also a little confusing at first.:(

# In my simple words, a  list is a Python data type that stores multiple values in a single
# variable. 

#One example of how a list could have been used in my previous coding assignments 
#as in the Paint Job With Functions would be storing the different costs calculated in the #program, such as labor cost, paint cost, tax amount, and total cost. The list
# could then be used to display all costs together, calculate the totals,
# or organize them more easily instead of handling each
# input/value separately with individual variables.(that is annoying to chase after and correct:(  )




#ASk user for value and return float.User prompted until we get
#valid input

def getFloatInput(s_prompt):
    while True:
        sUserInputVB = input(s_prompt + " ")
        try:
#converting string to float
            fValueVB = float(sUserInputVB)
            if fValueVB <= 0:
                print("Error. Please enter a value greater than 0.")
                continue
            return fValueVB
        except ValueError:
            print("Error. Please enter a numeric value greater than 0.")

#Computing Median
def getMedian (lSortedValuesListVB):
    
#Determine how many items are in the list
    iCountVB = len(lSortedValuesListVB)
    
    if iCountVB == 0:
        raise ValueError ("Median is undefined for an empty list.")
    
    iMidPVB = iCountVB //2
    
#If statement for if if the median is odd
    if iCountVB % 2 == 1:
        return float(lSortedValuesListVB[iMidPVB])
    
#The median of a list if there will be an even amount of numbers

    fLeftMiddleVB = lSortedValuesListVB[iMidPVB-1]

    fRightMiddleVB = lSortedValuesListVB[iMidPVB]

    fMedian = (fLeftMiddleVB + fRightMiddleVB) / 2.0
    return fMedian





#Code a function that holds a while loop that controls the entry of user input 
def get_yes_no (s_prompt):
    while True:
        sAnswerVB = input(s_prompt + " ").strip()

        if sAnswerVB in ("Y","y"):
            return True
        elif sAnswerVB in ("N","n"):
            return False



def main():
    print("Real Estate Analyzer")

#Code a list
    lSalesVB = []
    
#Add items to the list
    while True:
        fSalesPriceVB = getFloatInput("Enter the property value: ")

        lSalesVB.append(fSalesPriceVB)

#Call the "get_yes_no" function
        sKeepGoingVB = get_yes_no("Enter a Y or N value: ")

#If entered "N" break the loop
        if not sKeepGoingVB:
            break

#Sort from the smallest value to highest
    lSalesVB.sort()
    
#Print a header
    if len(lSalesVB) > 1:
        print(f"With {len(lSalesVB)} entries:")
    else:
        print(f"With {len(lSalesVB)} entry:")
        
#Format the Property output
    for iIndexVB, fValueVB in enumerate(lSalesVB, start=1):
        print(f"Property {iIndexVB:<14}${fValueVB:>14,.2f}")

#MIN VALUES
    fMinVB = min(lSalesVB)

#MAX VALUES
    fMaxVB = max(lSalesVB)

#Sum
    fTotalVB = sum(lSalesVB)

#Average

    fAverageVB = fTotalVB / len(lSalesVB)

#Median
    fMedianVB = getMedian(lSalesVB)

#Commision
    fCommissionVB = fTotalVB * 0.03
    

    #Output
    print(f"{'Minimum:':<20}${fMinVB:>20,.2f}")
    
    print(f"{'Maximum:':<20}${fMaxVB:>20,.2f}")
    
    print(f"{'Total:':<20}${fTotalVB:>20,.2f}")
    
    print(f"{'Average:':<20}${fAverageVB:>20,.2f}")
    
    print(f"{'Median:':<20}${fMedianVB:>20,.2f}")
    
    print(f"{'Commission:':<20}${fCommissionVB:>20,.2f}")

#Call the module and the function MAIN
if __name__ == "__main__":
    main()









