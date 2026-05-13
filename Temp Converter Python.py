#Name: Veronica Botyan
# Assignment: Temp Converter
# My favorite part (as always) was the print function. AND, displaying the if, elif, else.
#I struggled with the most with figuring out how to structure the != F,f or C,c. When it
#comes to coding assigments, my mind just goes haywire for some reason. It' like it tends to
#ovethink things.
#The if statement is for you to program the computer to make decisions for the inputs. The
#elif statement is basically and if within and if but different, it follows the first "if"
#and allows you to code extra "ifs" and "elses". The else function is to account for every
#type of data inputted that hasn't been filtered out through the if and elif statements.
# I used all three for my code, and as you cen see, they were all vital for the code to
#function.
#1. One thing I learned was to use the if/elif/else statements.
#2. Another thing I learned was the proper indentation.
#3. The third thing I learned was the Hungarian style of variable naming.


print("Veronica Botyan's Temp Converter:")

# Fahrenheit

fTempVB = float(input("Enter temperature: "))
sTempTypeVB = input("Is the temp F,f for Fahrenheit or C,c for Celsius? ")
if sTempTypeVB != "F" and sTempTypeVB != "f" and sTempTypeVB != "C" and sTempTypeVB != "c":
                    print("Enter an F or C")
elif sTempTypeVB == "F" or sTempTypeVB == "f":
                if fTempVB > 212:
                    print("Temp can not be > 212")
                else:
                    fCelsiusVB = (fTempVB - 32)*(5.0/9)
                    print("The Celsius equivalent is:", format(fCelsiusVB, "0.1f"))

#Celsius

elif sTempTypeVB == "C" or sTempTypeVB == "c":
                if fTempVB > 100:
                    print("Temp can not be > 100")
                else :
                    fFahrenheitVB = ((9.0/5.0) * fTempVB)+32
                    print("The Fahrenheit equivalent is:", format(fFahrenheitVB, "0.1f"))
                
    


                
                
                
 
