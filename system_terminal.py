count = 3

password = ""
authentication = False

while(password != "Reaper@2001"):
    password = input("Enter your password : ")
    if(password == "Reaper@2001"):
        authentication = True
        break
    if(password != "Reaper@2001"):
        count -= 1
        print("Wrong Password....Try again")
        print(f"{count} attempts remaining")
    if(count == 0):
        print("Number of attempts exceeded..Try again later")
        break


choice = ""
while(authentication):
    print("====System Terminal====")
    print("1.System Status")
    print("2.Calculator")
    print("3.Exit")
    choice = int(input("Enter your choice : "))
    if(choice == 1):
        print("System Online")
    elif(choice == 2):
        print("Calculator Running")
        num1 = int(input("Enter first Number : "))
        num2 = int(input("Enter second Number : "))
        print(f"Sum : {num1 + num2}")
    elif(choice == 3):
        break
    else:
        print("Invalid Choice")

print("System Terminated")


