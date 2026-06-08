
#Important:
# Use :
# Use indentation (4 spaces)     

##Symbol	Meaning
#  ==	    Equal to
#  !=	    Not equal to
#   >	    Greater than
#   <	    Less than
#   >=	    Greater than or equal
#   <=	    Less than or equal
print(5 == 9)
print(5 == 5)

#Basic if program 

age = 17

if age >= 18:
    print("adult")

#Basic elseif program  

age = 17

if age >= 18:
    print("adult")  
else:
    print("minor")  

    #OR

age = int(input("Enter your age: "))

if age >= 18:
    print("You are an Adult")
else:
    print("You are a Minor")

#Basic elif program     

age = int(input("Enter your age: "))

if age < 13:
    print("Child")

elif age < 20:
    print("Teenager")

else:
    print("Adult")

#Mini Project: Grade Checker

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

elif marks >= 50:
    print("Grade C")

else:
    print("Fail")    

#Python checks conditions from top to bottom.
#It stops at the first True condition. First True condition wins.    