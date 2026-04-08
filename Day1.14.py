#wap to accept phy,chem and maths subjects marks calculate total and percentage and if percentage is greater than equal to 60 and gender is equal to male so he is eligible for for placement else eligible for data entry job 

# Accept marks for three subjects
# physics = int(input("Enter Physics marks: "))
# chemistry = int(input("Enter Chemistry marks: "))
# maths = int(input("Enter Maths marks: "))

# # Accept gender input
# gender = input("Enter Gender (male/female): ").lower()

# # Calculate total and percentage
# total_marks = physics + chemistry + maths
# percentage = (total_marks / 300) * 100

# print(f"\n--- Results ---")
# print(f"Total Marks: {total_marks}")
# # print(f"Percentage: {percentage:.2f}%")

# # Check eligibility logic
# if percentage >= 60 and gender == "male":
#     print("Status: Eligible for Placement")
# else:
#     print("Status: Eligible for Data Entry Job")


# Input marks
phy = int(input("Enter Physics marks: "))
chem = int(input("Enter Chemistry marks: "))
math = int(input("Enter Maths marks: "))

# Input gender
gender = input("Enter gender: ")

# Calculations
total = phy + chem + math
per = total / 3

print("Total marks:", total)
print("Percentage:", per)

# Simple Logic
if per >= 60 and gender == "male":
    print("Eligible for Placement")
else:
    print("Eligible for Data Entry Job")