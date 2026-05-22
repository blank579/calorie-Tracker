# imports
import json
import requests
# define the fruit class '
class Fruit:
    def __init__(self, name, calories, sugar,family):
        self.__name=name 
        self.__family=family
        self.__sugar=sugar
        self.__calories=calories

    def getName(self):
            return self.__name

    def getCalories(self):
        return self.__calories

    def getSugar(self):
        return self.__sugar

    def getFamily(self):
        return self.__family

    def _str_(self):
        return f"{self.__name}:\nFamily:{self.__family} \nSugar: {self.__sugar} \nCalories"
    
 

    #functions to fetch the data from API and return it
def fetch_fruit_data(fruit_name):
    url = f"http://www.fruityvice.com/api/fruit/{fruit_name}"
    response = requests.get(url)

    fruit_data = response.json()
    return fruit_data
# list to store all the fruit objects 
fruits= []

# welcome the user.
print("welcome to the fruit Tracker")



#main program logic 
gameRunning= True
while gameRunning == True:
     #ask user for fruit 
 print("what fruit information would you like to see ?")
 userChoice=input(">") 

# call out API function
fruits_json = fetch_fruit_data(userChoice)

# create the fruit objects 
newFruit = Fruit(fruits_json["name"], fruits_json["nutirtions"] ,fruits_json["calories "],fruits_json ["sugar"], fruits_json ["family"],  )
   
    # display fruit info
print(newFruit)
   
    # append the fruit to our list
fruits.append(newFruit)
   
    # ask the user for another fruit 
print("Do you want to add another fruit another fruit? (y/n)")

   
    # display total calors of all fruits 
total=0
for item in fruits:
    total += item.getCalories()
    print(f" total calories: {total}")

for item in fruits:
    total += item.getSugar()
    print(f" total sugar: {total}")