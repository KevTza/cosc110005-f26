'''
You have now progressed beyond the midpoint of this course and would like to 
write a program to calculate your midterm mark. The description on how your 
midterm mark was calculated is in the course outline. Please refer back to the 
course outline for details.
Your program must ask the user for their marks for each assessment, ordered by 
type. The assessments include the Pre-Class Activities, Class Exercises, the first 
Test. Once the user finishes their entry, calculate and display the user’s grade as 
a percentage and their percentage for each type of assessment.
Your user may not always enter the correct details when asked. Ensure your 
program can identify that and guide the user on entering valid data

Input:
    Get mark for each assessment in a list for each type.

Output:
    Display average for each assessment type and average for all assessment types combined.

Steps inbetween:
    Add all entries to each respective list together, then divide by number of entries in that list.
    Add all averaged list values together and average by number of lists.

Pseudo code or flowchart:
    Please see flowchart.

'''

exercises = list()
assignments = list()
tests = list()
x = False
y = False
z = False
exercises_average = 0
assignments_average = 0
tests_average = 0


def addtolist(some_list, flag):
    while flag == False:
        try:
            mark = str(input())
            if mark.isnumeric() == True:
                if int(mark) <= 100:
                    some_list.append(mark)
                elif int(mark) >=100:
                    raise ValueError
            elif mark == "x":
                flag = True
            elif mark != "x":
                raise ValueError
        except ValueError:
            print("Please input either a valid mark of 100 or less, or x to exit.")

def gradeaverage(some_list):
    listaverage = 0
    for grade in some_list:
        listaverage += int(grade)
    listaverage /= len(some_list)
    return listaverage


print("This program will ask you for your marks as percentages for every assessment you have had so far in this class.\n"
      "There are three categories of assessment: Class Exercises, Assignments, and Tests.\n")


print("Please input your marks for all of your class exercises. Input x to finish adding.")

addtolist(exercises, x)


print("Please input your marks for all of your assignments. Input x to finish adding.")

addtolist(assignments, y)


print("Please input your marks for all of your tests. Input x to finish adding.")

addtolist(tests, z)


exercises_average = gradeaverage(exercises)

print(f"Your mark average for your exercises is :{exercises_average:.2f}.")


assignments_average = gradeaverage(assignments)

print(f"Your mark average for your assignments is :{assignments_average:.2f}.")


tests_average = gradeaverage(tests)

print(f"Your mark average for your tests is :{tests_average:.2f}.")


total_average = exercises_average + assignments_average + tests_average
total_average /= 3

print(f"Your overall average for your class is :{total_average:.2f}.")

str(input("Press enter to exit program."))