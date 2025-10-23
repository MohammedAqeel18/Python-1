person = {"Name":"Aqeel" ,"Age":"20" , }
print(person["Name"])

person["Language"] = "React.js"
for key, value in person.items():
    print(key, "->" , value)