##list 
my_skills=["React","JavaScript","Python" , "Tailwind css","Css"]
print(my_skills[0])
print(my_skills[2])
print(my_skills[-1])

#First Skill : React
# Second Skill : JavaScript
# Last Skill : CSS
# Total Skills : 5
line="="*40
print(line)
print(f"First Skill   : {my_skills[0]}")
print(f"Second Skill : {my_skills[1]}")
print(f"Last Skill : {my_skills[-1]}")
print(f"Total Skills : {len(my_skills)}")

print(line)


my_skills = [
    "React",
    "JavaScript",
    "Python"
]
print(my_skills)
my_skills.append("Git")
print(my_skills)
my_skills.insert(0,"HTML")
print(my_skills)
my_skills.remove("JavaScript")
print(my_skills)
my_skills.pop()
print(my_skills)


#loops
languages = [
    "Python",
    "JavaScript",
    "Java",
    "Go",
    "Rust"
]

for language in languages:
    print(f"i Know {language}")
for index,skill in enumerate(languages, start=1):
    print(f"{index}  {skill}")
    
shopping_cart = [
    "Milk",
    "Bread",
    "Eggs",
    "Rice",
    "Butter"
]  
print("Shopping Cart Items:")
for index, item in enumerate(shopping_cart,start=1):
    print(f"{index} {item}")
print("Total Items in Shopping Cart:", len(shopping_cart))


numbers = [10, 15, 20, 25, 30, 35]
for number in numbers:
    if number % 2 != 0:
       
  
        continue
  
    print(f"{number} is even")   
    
for number in numbers:
    if number % 2 == 0:
        print(f"{number} is even")
    if number % 2 != 0:
        print(f"{number} is odd")
    

#tuple
person = (
    "Anil",
    22,
    "Hyderabad",
    "React Developer"
)
print(person[0])
print(person[1])
print(person[2])
print(person[3])
for index ,value in enumerate(person , start=1):
    print(f"{index}:{value}")
print(f"length of tuple is {len(person)}")
print(person[-1])

name,age,city,role=person
print(f"{name} is {age} years old , lives in {city} and works as a {role}.")



#sets

skills = [
    "React",
    "Python",
    "React",
    "JavaScript",
    "Python",
    "AI"
]
convert_to_set = set(skills)
print(convert_to_set)
convert_to_set.add("git")
print(convert_to_set)
convert_to_set.remove("React")
print(convert_to_set)
print(f"the total number of unique skills is {len(convert_to_set)}")


#dictionaries
student = {
    "name":"anil",
    "age":22,
    "city":"Hyderabad",
    "skills":[
        "React",
        "Python",
        "JavaScript",
       
    ]
}
print(student["name"])
print(student["city"])
print(student["skills"][0])
student["goal"]="Ai"
student["age"]=23
print(student)

for key ,value in student.items():
    print(f"{key}:{value}")
    
    
student = {
    "name": "Anil",
    "age": 22,
    "address": {
        "city": "Hyderabad",
        "state": "Telangana"
    },
    "skills": [
        "React",
        "Python",
        "JavaScript"
    ]
}
print(student["name"])
print(student["address"]["city"])
print(student["address"]["state"])
print(student["skills"][-1])
student["goal"] = " AI Engineer"
print(student)
for key,value in  student.items():
    print(key,value)