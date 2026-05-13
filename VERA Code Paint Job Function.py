

#Veronica Botyan :)
#Code Paint Job Function
#1.)One thing I liked about this assignment was seeing how all the functions
#worked together to create a full program. I was very satisfied once my code finally worked, as naming the variables and keeping track was a total hassle. Lol. 

#2.)One thing I struggled with was keeping track of variable names and making
# sure they matched inside different functions. I also struggled with
# indentation and trying to figure out why some variables worked in one function
# but not another

#3.)To put it simply, function is a block of code that performs a specific
# task when it is called. Functions help organize programs into smaller
# sections instead of putting everything into one giant block of code.
# To code a function, you use "def", give the function a name, and place
# the code inside the indented block underneath it.Hopefully you also manage to keep track
#of your variables……..


#In my own words, here are two  reasons why functions are important:
#
# 1. Functions help keep programs organized and easier to read.
#
# 2. Functions let programmers reuse code instead of rewriting the same
# code multiple times.:)



#Importing math module section-----
import math

#Coding up the main function that will call other functions 
#Creating varaibles to store float values returned by getFloatInput function--------



def main():
    fSquareFeetOfWallVB = getFloatInput("What is wall space area in square feet: ")
    
    fPaintPriceVB = getFloatInput("What is the price per gallon of the paint:  ")
    
    fFeetPerGallonOfPaintVB = getFloatInput("What is the feet per gallon: ")
    
    fLaborHoursPerGallonVB = getFloatInput("How many labor hours are there per gallon: ")
    
    fPaintingLaborChargePerGallonVB = getFloatInput("What is the labor charge per hour: ")


#Coding input statement for type of state person lives in, along with person's last name----------
    sStateJobVB = input("Enter your state where you job is --> Choose from --> (ME, MA, NH, RI, CT, VT): ")
    
    sCustomerLastNameVB = input("Enter customer's last name: ")

    

# Coding variables for passing functions and passing parameters for calculation-------
    
    iGallonsVB = getGallonsOfPaint(fSquareFeetOfWallVB, fFeetPerGallonOfPaintVB)
    
    fLaborHoursVB = getLaborHours(iGallonsVB, fLaborHoursPerGallonVB)
        
    fLaborCostVB = getLaborCost(fLaborHoursVB, fPaintingLaborChargePerGallonVB)
    
    fPaintCostVB = getPaintCost(iGallonsVB, fPaintPriceVB)
    
    fTaxRateVB = getSalesTax(sStateJobVB)
    
    fTaxAmmountVB = (fPaintCostVB + fLaborCostVB) * fTaxRateVB



#Call the calculating function that displays on screen + passing parameters above


    showCostEstimate(iGallonsVB, fLaborHoursVB, fLaborCostVB, fPaintCostVB, fTaxAmmountVB, sCustomerLastNameVB)

#Function coded to check for correct value input and to return a value--------
    
def getFloatInput(sPrompt):
    while True:
        try:
            floatInput = float(input(sPrompt))
            if floatInput <= 0:
                print("Must enter a positive number greater than zero")
            else:
                return floatInput
        except ValueError:
            print("Must enter a numeric value")


# Function coded to calculate the amount of gallons needed-------

def getGallonsOfPaint(fSquareFeetOfWallVB, fFeetPerGallonOfPaintVB):
    iGallonVB = math.ceil(fSquareFeetOfWallVB / fFeetPerGallonOfPaintVB)
    return iGallonVB

#Function coded to  calculate how many hours spent  working using the total amount of gallons-------
# Coonvert to float the multiplied total gallons of paint by labor hours

def getLaborHours(iGallonsVB, fLaborHoursPerGallonVB):
    fLaborHoursVB = float(iGallonsVB * fLaborHoursPerGallonVB)
    return fLaborHoursVB

# Function coded for calculating the cost of labor-----
# Multipy labor hours by painting labor per hour (after converted to float)----------------

def getLaborCost(fLaborHoursVB, fPaintingLaborChargePerGallonVB):
    fLaborCostVB = float(fLaborHoursVB * fPaintingLaborChargePerGallonVB)
    return fLaborCostVB

#Function used for calculating the cost of painting the required area ----------------------
#Multipy gallons by price per gallon (converted to float)

def getPaintCost(iGallonsVB, fPaintPriceVB):
    fPaintCostVB = float(iGallonsVB * fPaintPriceVB)
    return fPaintCostVB

# Findthe sales sax
#if/elif/else statements used to determine which state was inputted-----------------------------------

def getSalesTax(state):
    if state == "CT":
        return 0.06
    elif state == "ME":
        return 0.085
    elif state == "MA":
        return 0.0625
    elif state == "NH":
        return 0.0
    elif state == "RI":
        return 0.07
    elif state == "VT":
        return 0.06
    else:
        return 0.0


# Function that outputs all calculationsn to the screen--------------
def showCostEstimate(iGallons,fLaborHours,fLaborCost,fPaintCost,fTaxAmmount,sCustomerLastName):

#Code a file name:
    filename = f"{sCustomerLastName}_PaintJobOutput.txt"

#Code a variable that stores all total expenses including tax ammount------------
    fTotalCostVB = fLaborCost + fPaintCost + fTaxAmmount
    

#Open the file with the "with" statement
#Write everything on file including the "\n" that will be displayed on screen--------

    with open(filename,"w") as outgoing_file:
        outgoing_file.write(f"Gallons of Paint: {iGallons}\n")
        
        outgoing_file.write(f"Hours of Labor: {fLaborHours:.2f}\n")
        
        outgoing_file.write(f"Labor Charges: ${fLaborCost:.2f}\n")
        
        outgoing_file.write(f"Paint Charges: ${fPaintCost:.2f}\n")
        
        outgoing_file.write(f"Tax: ${fTaxAmmount:.2f}\n")
        
        outgoing_file.write(f"Total Cost: ${fTotalCostVB:.2f}\n")

#Code print statements to display the totals calculations (w/ formatting)----------

        print(f"Gallons of Paint: {iGallons} ")
    
        print(f"Hours of Labor: {fLaborHours:.2f} ")
    
        print(f"Labor Charges: ${fLaborCost:,.2f} ")
    
        print(f"Paint Charges: ${fPaintCost:,.2f} ")
    
        print(f"Tax: ${fTaxAmmount:.2f} ")
        
        print(f"Total cost: ${fTotalCostVB:,.2f} ")
    
    print(f"File: {filename} was created")


#Call the main function

if __name__ == "__main__":
    main()


