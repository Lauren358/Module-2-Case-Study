"""
Author: Lauren Davis
File name: Mod2CaseStudy.ipynb
Description: In this program the user will enter a student's last name, first name, and the GPA of the student. If the student's last name is entered as "ZZZ" then the program will automatically exit. If the GPA entered is 3.25 or more will cause the program to print a message that the student made Honor Roll, if the GPA is 3.5 or more both a message for the Honor Roll and a message saying the student has made the Dean's List will show.
"""

last_name= input("Enter student's last name: ")

if last_name == "ZZZ":
    exit()

first_name = input("Enter student's first name: ")
GPA= float(input("Enter GPA: "))

if GPA >= 3.25:
    print("You have made the Honor Roll!")

if GPA >= 3.5:
    print("You have made it to the Dean's List!")