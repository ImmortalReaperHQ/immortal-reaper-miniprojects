agent = {
    "name" : "immortal",
    "version" : "1.0",
    "status" : "online",
    "tools" : [
        {
            "name" : "port scanner",
            "description" : "analyzes port",
            "enabled" : True
        },
        {
            "name" : "file reader",
            "description" : "reads file for any suspicious things",
            "enabled" : False
        },
        {
            "name" : "firewall",
            "description" : "blocks anonyms ip's",
            "enabled" : True
        }
            ],
    "modes" : ("recon" , "analysis" , "defense" , "report"),

    "discovered_ip" : {"198.51.100.10","198.51.100.11","203.0.113.20","10.240.0.5"},
    "authorized_ip" : {"10.240.0.5","203.0.113.21","198.51.100.10","203.0.131.20"}
}

def display_agent():
    for key,values in agent.items():
        print(f"{key} : {values}")


def display_modes():
    for mode in agent["modes"]:
        print(mode)

def tool_status():
    for status in agent["tools"]:
        print(f"{status['name']} : {status['enabled']}")
        

def ip_analysis():
    print("Discovered and Authorized : ",agent["authorized_ip"] & agent["discovered_ip"])
    print("Discovered but not Authorized : ",agent["discovered_ip"] - agent["authorized_ip"])
    print("Authorized but not Discovered : ",agent["authorized_ip"] - agent["discovered_ip"])

choice = ""
while(choice != 5):

    print("""====Main Menu====
            1.Display agent
            2.Display modes
            3.Display tool status
            4.Analyze IPs
            5.Exit""")
    choice = int(input("Enter your choice : "))
    if(choice == 1):
        display_agent()
    elif(choice == 2):
        display_modes()
    elif(choice == 3):
        tool_status()
    elif(choice == 4):
        ip_analysis()
    elif(choice == 5):
        print("System exiting")
        break
    else:
        print("Invalid Choice")