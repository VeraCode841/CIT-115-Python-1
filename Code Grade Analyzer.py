#Veronica Botyan
#Code: Grade Analyzer
#My fav part about this were the inputs I did on my variables, and writing out
#all of the elifs for my letter grade determination section.
#I struggled most of all with figuring out how the system would detect which
#test score would be considered the lowest.
#3 things I learned:
#1. Correctly assigning the multiple letter grades and overall working with the
#multitudes of ifs and elifs.
#2. I also learned how to correctly use the f'strings in Python, and once more
#writing equations in Python.
# Another thing I learned was fixing all of the syntax errors, and correctly
#indenting the if's and elif's and else's out there. Also, keeping an eye for
#misspelled variables.
#Overall this project was really fun. Builds trust with Python.....


#Ask for name

sNameVB = input("Name of person that we are calculating the grades for: ")

#Get test scores from user.

iTestScore1VB = int(input("Enter your first test score "))
iTestScore2VB = int(input("Enter your second test score "))
iTestScore3VB = int(input("Enter your third test score "))
iTestScore4VB = int(input("Enter your fourth test score "))
                    
#Error message if value is less than 0.

if iTestScore1VB < 0 or iTestScore2VB < 0 or iTestScore3VB < 0 or iTestScore4VB < 0:
                    print("Test scores must be greater than 0")
                    exit()
                    
#Prompts user to drop lowest grade or not.
                    
sDropValueVB = input("Do you wish to drop the lowest grade? Y or N? ")
if sDropValueVB != "Y" and sDropValueVB != "N":
                        print("Enter Y or N to Drop the Lowest Grade.")
                        exit()

#Determines how the program will calculate lowest score if either variable is the lowest.
#If input is Y
                    
if sDropValueVB == "Y":
    if iTestScore1VB <= iTestScore2VB and iTestScore1VB <= iTestScore3VB\
    and iTestScore1VB <= iTestScore4VB:
                            iLowestScoreVB = iTestScore1VB
    elif iTestScore2VB <= iTestScore1VB and iTestScore2VB <= iTestScore3VB\
                            and iTestScore2VB <= iTestScore4VB:
                            iLowestScoreVB = iTestScore2VB
    elif iTestScore3VB <= iTestScore1VB and iTestScore3VB <= iTestScore2VB\
                            and iTestScore3VB <= iTestScore4VB:
                            iLowestScoreVB = iTestScore3VB
    else:
         iLowestScoreVB = iTestScore4VB
                             
#Determines how to calculate average depending on type of input (Y/N). Outputs average of test scores.
if sDropValueVB == "Y":
    fAverageScoreVB = (iTestScore1VB + iTestScore2VB + iTestScore3VB + iTestScore4VB - iLowestScoreVB) / 3
                       
else:
    fAverageScoreVB = (iTestScore1VB + iTestScore2VB + iTestScore3VB + iTestScore4VB) / 4
     
                    
#Determines letter grade based off of average score.
if fAverageScoreVB >= 97.0:
                    sLetterGradeVB = "A+"
                    
elif fAverageScoreVB >= 94.0:
                    sLetterGradeVB = "A"
                    
elif fAverageScoreVB >= 90.0:
                    sLetterGradeVB = "A-"
                    
elif fAverageScoreVB >= 87.0:
                    sLetterGradeVB = "B+"
                    
elif fAverageScoreVB >= 84.0:
                    sLetterGradeVB = "B"
                    
elif fAverageScoreVB >= 80.0:
                    sLetterGradeVB = "B-"
                    
elif fAverageScoreVB >= 77.0:
                    sLetterGradeVB = "C+"
                    
elif fAverageScoreVB >= 74.0:
                    sLetterGradeVB = "C"
                    
elif fAverageScoreVB >= 70.0:
                    sLetterGradeVB = "C-"
                    
elif fAverageScoreVB >= 67.0:
                    sLetterGradeVB = "D+"
                    
elif fAverageScoreVB >= 64.0:
                    sLetterGradeVB = "D"
                    
elif fAverageScoreVB >= 60.0:
                    sLetterGradeVB = "D-"
                   
else:
                    sLetterGradeVB = "F"

#Output Section:

print(f'Name:{sNameVB}')
print(f'The average test score is: {fAverageScoreVB:.1f}')
print(f'The letter grade is: {sLetterGradeVB}')
      
                    








                    
                

                
