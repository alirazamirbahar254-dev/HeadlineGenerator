# we going to make a facknews headlines#

#import random module
import random

#list of subjects for making program
subjects = [
"aliraza",
"aliaman",
"alijaan",
"kashan",
"junaid",
"shahzaad",
"munwer",
"imraan",
"ahsaan",
"madad"
]    

# creat a list of actions
actions = [
"Eating",
"Sleeping",
"Reading",
"Writing",
"Walking",
"Watching",
"Playing",
"Studying",
"Cooking",
"Swimming"
]

#creat a list of things.
places = [  

"under the table",
"behind the door",
"beside the car",
"between the trees",
"near the house",
"above the clouds",
"inside the box",
"outside the room",
"across the street",
"through the tunnel"
]

#start a while loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place  = random.choice(places)

# a headline variable
    headline = f"BREAKING NEWS:😯 {subject} {action} {place}"
    print("\n" +headline)

    user_input=input("DO YOU WANT ANY OTHER BREAKING NEWS? (YES/NO)").strip().lower()
    if user_input == "no":
        break

#good by message
print("\nthnak's for using our fack headline creator, have  a fun day")

