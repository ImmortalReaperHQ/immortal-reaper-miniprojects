tools = [
    {
        "name" : "log analyzer",
        "description" : "analyzes log entries",
        "enabled" : True
    },
    {
        "name" : "port scanner",
        "description" : "scans ports",
        "enabled" : True
    },
    {
        "name" : "anti-virus",
        "description" : "scans and blocks suspicious files",
        "enabled" : False
    }
]

def display():
    for key in tools:
        print(key)



def search_tool():
    search = input("Enter the name of the tool : ")
    found = False
    
    for key in tools:
    
        if(key["name"] == search):
            found = True
            print("Found")
            print(key["description"])
            print(key["enabled"])
            break

    if(not found):
        print("Not found")

def enable():
    search = input("Enter the name of the tool : ")
    found = False
    for key in tools:
        if key["name"] == search:
            found = True
            print("tool found")
            if key["enabled"] == True:
                print("already enabled")
            else:
                key["enabled"] = True
                print("The tool has been enabled")
    if(not found):
        print("Tool not found")

def disable():
    search = input("Enter the name of the tool : ")
    found = False
    for key in tools:
        if key["name"] == search:
            found = True
            print("tool found")
            if key["enabled"] == False:
                print("already disabled")
            else:
                key["enabled"] = False
                print("the tool has been disabled")
    if(not found):
        print("Tool does not exist")


def tool_statistics():
    count = {
        "enabled" : 0,
        "disabled" : 0
    }

    for tool in tools:
        if tool["enabled"]:
            count["enabled"] += 1
        else:
            count["disabled"] +=1

    print(count)
    total = len(tools)
    print(total)



print("""===== TOOL REGISTRY =====

            1. Display Tools
            2. Search Tool
            3. Enable Tool
            4. Disable Tool 
            5. Tool Statistics  
            6. Exit""")

choice = ""
while(choice != 6):
    choice = int(input("enter your choice : "))
    if(choice == 1):
        display()
    elif(choice == 2):
        search_tool()
    elif(choice == 3):
        enable()
    elif(choice == 4):
        disable()
    elif(choice == 5):
        tool_statistics()
    elif(choice == 6):
        break
    else:
        print("invalid choice")

    









