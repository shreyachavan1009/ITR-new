#INPUT FROM USER 

Name = input("Enter Name :")
Roll_no = int(input("Enter Roll No :"))
Maths = float(input("Enter marks for sub Maths :"))
Eng = float(input("Enter marks for sub English"))
Hindi = float(input("Enter marks for sub Hindi"))
Mara = float(input("Enter marks for sub Mara"))
History = float(input("Enter marks for sub History"))

# PRINTING NAME AND ROLL NUMBER
print("---------------- Student Result ---------------")
print(Name)
print(Roll_no)

# CALCULATING MARKS

per = (Maths+Eng+Hindi+Mara+History)/5

if per > 90 :
    print("Grade A+")
    
elif per > 80 :
    print("Grade A")
elif per > 70:
    print("Grade B")
elif per > 60 :
    print("Grade C")
elif per > 50 :
    print("Grade D")
elif per > 40 :
    print("Grade E")
else :
    print("Fail !!!")
    
import matplotlib.pyplot as plt


plt.bar(Name,per)
plt.title("Students Marks")
plt.show() 