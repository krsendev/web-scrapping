import json
import os

DATA_FILE = "data.json"

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

def loadData():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def saveData(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def addCountry(countryName, capitalCity, population, area):
    data = loadData()
    countryId = max([item["id"] for item in data], default=0) + 1
    data.append({
        "id": countryId, 
        "Country": countryName, 
        "Capital": capitalCity, 
        "Population": population, 
        "Area": area
        })
    saveData(data)
    print(f"'{countryName}' successfully added to '{DATA_FILE}'")

def showAll():
    data = loadData()
    if not data:
        print("Not Found!")
    for country in data:
        print(f"Country Id: {country['id']}\nCountry Name: {country['Country']}\nCapital City: {country['Capital']}\nPopulation: {country['Population']}\nArea (km^2): {country['Area']}\n")

def editCountry(countryId, newCountryName, newCapitalCity, newPopulation, newArea):
    data = loadData()
    for country in data:
        if country["id"] == countryId:
            country["Country"] = newCountryName
            country["Capital"] = newCapitalCity
            country["Population"] = newPopulation
            country["Area"] = newArea
            saveData(data)
            print(f"Id {countryId} succesfully updated!")
            return
    print("Id not found.")

def deleteCountry(countryId):
    data = loadData()
    new_data = [country for country in data if country["id"] != countryId]
    saveData(new_data)
    print(f"Id {countryId} succesfully deleted.")

def menu():
    while True:
        print("\nCRUD MENU")
        print("(1) Add Country")
        print("(2) Show All Countries")
        print("(3) Edit Country")
        print("(4) Delete Country")
        print("(5) Exit.")
        select = input("Select: ")
        if select == "1":
            countryName = input("Country: ")
            capitalCity = input("Capital: ")
            population = int(input("Population: "))
            area = float(input("Area: "))
            addCountry(countryName, capitalCity, population, area)
        elif select == "2":
            showAll()
        elif select == "3":
            countryId = int(input("Country Id: "))
            newCountryName = input("Country: ")
            newCapitalCity = input("Capital: ")
            newPopulation = int(input("Population: "))
            newArea = float(input("Area: "))
            editCountry(countryId, newCountryName, newCapitalCity, newPopulation, newArea)
        elif select == "4":
            countryId = int(input("Country Id: "))
            deleteCountry(countryId)
        elif select == "5":
            break

if __name__ == "__main__":
    menu()