# Health Management System:
# 3 clients:- Harry,Rohan & Hammad
# Total 6 files
# Write a function that when executed takes an input client name
# One more function to retrieve exercises or diet for any client
def getdate():
    import datetime
    return datetime.datetime.now()

import datetime
def gettime():
    return datetime.datetime.now()
def take(n):
    if n==1:
        s=int(input("Enter 1 for exercise & 2 for food:\n"))
        if(s==1):
            value=input("Type here:\n")
            with open("Harry-exer.txt","a") as f:
                f.write(str([str(gettime())])+": "+value+"\n")
            print("Successfully written")
        elif(s==2):
            value=input("Type here:\n")
            with open("Harry-diet.txt","a") as f:
                f.write(str([str(gettime())])+":" +value+"\n")
            print("Successfully written")
    elif(n==2):
        s=int(input("Enter 1 for exercise & 2 for diet:\n"))
        if s==1:
            value=input("Type here:\n")
            with open("Rohan-exer.txt","a") as f:
                f.write(str([str(gettime())])+":" +value+"\n")
            print("Successfully written")
        elif s==2:
            value=input("Type here:\n")
            with open("Rohan-diet.txt","a") as f:
                f.write(str([str(gettime())])+":" +value+"\n")
            print("Successfully written")
    elif n==3:
        s=int(input("Enter 1 for exercise & 2 for food:\n"))
        if s==1:
            value=(input("Type here:\n"))
            with open("Hammad-exer.txt","a") as f:
                f.write(str([str(gettime())])+ ":" +value+"\n")
            print("Successfully written")
        elif s==2:
            value = (input("Type here:\n"))
            with open("Hammad-diet.txt", "a") as f:
                f.write(str([str(gettime())]) + ":" +value+"\n")
            print("Successfully written")
    else:
        print("Please enter valid input 1 for Harry , 2 for Rohan & 3 for Hammad")
def retrieve(n):
    if n==1:
        s = int(input("Enter 1 for exercise & 2 for food:\n"))
        if(s==1):
            with open("Harry-exer.txt") as f:
                for i in f:
                    print(i,end="")
        elif(s==2):
            with open("Harry-diet.txt") as f:
                for i in f:
                    print(i,end="")
    elif(n==2):
        s=int(input("Enter 1 for exercise & 2 for food:\n"))
        if s==1:
            with open("Rohan-exer.txt") as f:
                for i in f:
                    print(i,end="")
        elif(s==2):
            with open("Rohan-diet.txt") as f:
                for i in f:
                    print(i,end="")
    elif (n == 3):
        s = int(input("Enter 1 for exercise & 2 for food:\n"))
        if s == 1:
            with open("Hammad-exer.txt") as f:
                for i in f:
                    print(i, end="")
        elif (s == 2):
            with open("Hammad-diet.txt") as f:
                for i in f:
                    print(i, end="")
    else:
        print("Please enter valid input Harry,Rohan & Hammad")

print("Health Management System:")
a=int(input("Press 1 for log the value & 2 for retrieve:\n"))

if a==1:
    c=int(input("Press 1 for Harry, 2 for Rohan & 3 for Hammad:\n"))
    take(c)
else:
    c=int(input("Press 1 for Harry, 2 for Rohan & 3 for Hammad:\n"))
    retrieve(c)


