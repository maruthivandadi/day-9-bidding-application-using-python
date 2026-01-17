

# #python dictoniary
# #project : auction bidding programm

# #==================================recap of dictionary=============================================================#
# #======@basic@========#
# # participants = {"name":20019,"name2":34352}
# # print(participants)
# # print(participants["name"]) #no indexing can be done you have to give the key value
# #Dictionaries are changeable, meaning that we can change, add or remove items after the dictionary has been created.
# #same key cant be allowed but same value can be assigned but not key
# #print(len(participants)) #each pair is counted as one

# #the value of particular key can be of any datatype
# example = {"int":2,"bool":False,"list":[1,2,3,4]}
# print(example)

# #====@accesing the values@====#

# #individually accesing
# #1.get()
# dictionary = {"name":"automobile car","model":"ALTO 800","YEAR":2007}
# print(dictionary.get("model")) # this will take the key as input and gives the value as output.
# #2 Giving directly the key as input in indexing manner
# print(dictionary["model"])

# #All at once
# #1.key()
# print(dictionary.keys())#gives all the key names

# #2.values()
# print(dictionary.values())#gives all the values of this dictionary

# #3.items()
# print(dictionary.items())#gives the pair of key-value

# #======@changing the values@====#
# #1.using key
# changing = {"Name":"Maruthi" , "Age":18 , "city" : "kadapa"}
# changing["Name"] = "Karthik"

# #2.using update()
# changing.update({"Name" : "Ramana"})#this will update the corresponing key with the given values



import os

def clearscreen():
    os.system('cls' if os.name == 'nt' else 'clear')



print("\n\nActuall thing of project starts from here\n")
participants = {"name":[] , "bid-amount":[]}

bidding_stat = True

while bidding_stat == True:
   

    name = input("Please Enter the name of the bidder : ")
    bid = int(input("Enter your bidding amount: "))

    participants["name"].append(name)
    participants["bid-amount"].append(bid)


    passing = input("still any one are there to bid (yes/no) : ")

    if passing == "yes":
        bidding_stat = True
        clearscreen()
        print("\n")
    elif passing == "no":
        bidding_stat = False
        print("\n")
    
participants_names = participants["name"]
bid_amount = participants["bid-amount"]

max = 0




for i in range(len(bid_amount)):
    if bid_amount[i] > max:
        max = bid_amount[i]
        
print("The winner of the game is",participants_names[i],"With the bidding amount of :",max)       
    















