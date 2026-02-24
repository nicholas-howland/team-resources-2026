import os
approvedusers="approved.txt"

#read approved users
userlist = []
with open(approvedusers,'r') as usersAPPROVED:
    for user in usersAPPROVED:
        userlist.append(user.strip())



#make temp copy of passwd and read it
os.system("cp /etc/passwd /tmp/passwd")
os.system("chmod 700 /tmp/passwd")
usersToRemove = []
with open("/tmp/passwd",'r') as passwd:
    for line in passwd:
        usersToRemove.append(line.split(":")[0])
os.system("rm /tmp/passwd")

for user in usersToRemove:
    if user not in userlist:
        choice = input(f"Do you want to remove {user} from the system? (y/n) or cancel(c)?: ")
        if choice.lower() == "y" or choice.lower() == "yes":
            os.system(f"userdel {user}")
        elif choice.lower() == "n" or choice.lower()  == "no":
            print(f"{user} will not be removed")
        elif choice.lower() == "c" or choice.lower() == "cancel":
            exit()
        else:
            print("bruh")
