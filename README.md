# 🚀 Agentic AI Journey

Hi, I'm Anil!

I'm a Frontend Developer with 1 year of experience in React and JavaScript.

This repository documents my journey from Python fundamentals to becoming an AI Engineer specializing in:

- Python
- APIs
- Machine Learning
- Deep Learning
- LLMs
- RAG
- LangChain
- LangGraph
- MCP
- AI Agents

## Progress

### Phase 0 – Python
- ✅ Day 1: Variables, Data Types, Input/Output
- ✅ Day 2: Operators, Type Conversion, Strings
- ⏳ Day 3: Lists, Tuples, Sets, Dictionaries

I'll be sharing my progress, projects, and learnings consistently as I grow.

# 📅 Day 4 Notes – Python Data Structures (Tuple, Set & Dictionary)

## 🎯 Learning Objective

Understand Python's core data structures and when to use each one.

---

# 1. Tuple

## Definition

A **Tuple** is an ordered and immutable collection.

Once created, its values cannot be modified.

### Syntax

```python
person = ("Anil", 22, "Hyderabad")
```

---

## Characteristics

* Ordered ✅
* Immutable ✅
* Allows Duplicates ✅
* Supports Indexing ✅

---

## Accessing Values

```python
print(person[0])
print(person[-1])
```

---

## Looping Through a Tuple

```python
for value in person:
    print(value)
```

---

## Useful Methods

### count()

Counts how many times a value appears.

```python
numbers = (10, 20, 30, 20)

print(numbers.count(20))
```

Output

```
2
```

---

### index()

Returns the index of the first occurrence.

```python
numbers = (10, 20, 30, 20)

print(numbers.index(20))
```

Output

```
1
```

---

## Tuple Unpacking

```python
person = ("Anil", 22, "Hyderabad")

name, age, city = person
```

---

## When to Use Tuples

Use tuples when data should never change.

Examples:

* Date of Birth
* GPS Coordinates
* Configuration values
* Fixed settings

---

# 2. Set

## Definition

A **Set** is an unordered collection of unique values.

Duplicate values are automatically removed.

### Syntax

```python
skills = {"React", "Python", "React"}
```

Output

```
{'React', 'Python'}
```

---

## Characteristics

* Ordered ❌
* Mutable ✅
* Duplicate Values ❌
* Indexing ❌

---

## Adding Values

```python
skills.add("Git")
```

---

## Removing Values

```python
skills.remove("React")
```

---

## Length

```python
len(skills)
```

---

## Converting List to Set

```python
skills = [
    "React",
    "Python",
    "React",
    "AI"
]

unique_skills = set(skills)
```

---

## Common Set Operations

### Union

```python
python = {"Anil", "Rahul"}
react = {"Anil", "Kiran"}

print(python | react)
```

---

### Intersection

```python
print(python & react)
```

---

### Difference

```python
print(python - react)
```

---

## When to Use Sets

Use sets when:

* Removing duplicate values
* Finding unique items
* Comparing groups of data

Examples:

* Unique email addresses
* Unique skills
* Unique keywords

---

# 3. Dictionary

## Definition

A **Dictionary** stores data as **key-value pairs**.

### Syntax

```python
student = {
    "name": "Anil",
    "age": 22,
    "city": "Hyderabad"
}
```

---

## Characteristics

* Ordered ✅ (Python 3.7+)
* Mutable ✅
* Duplicate Keys ❌
* Access by Key ✅

---

## Access Values

```python
print(student["name"])
print(student["city"])
```

---

## Add New Key

```python
student["goal"] = "AI Engineer"
```

---

## Update Value

```python
student["age"] = 23
```

---

## Remove Value

```python
student.pop("goal")
```

---

## Dictionary Methods

### keys()

```python
student.keys()
```

---

### values()

```python
student.values()
```

---

### items()

```python
student.items()
```

---

### get()

Safely retrieves a value without raising an error if the key is missing.

```python
student.get("salary")
```

With a default value:

```python
student.get("salary", "Not Available")
```

---

## Loop Through Dictionary

### Keys

```python
for key in student:
    print(key)
```

---

### Values

```python
for value in student.values():
    print(value)
```

---

### Keys and Values

```python
for key, value in student.items():
    print(key, value)
```

---

# Nested Dictionary

```python
student = {
    "name": "Anil",
    "address": {
        "city": "Hyderabad",
        "state": "Telangana"
    }
}
```

Access nested values:

```python
print(student["address"]["city"])
```

---

# Dictionary with List

```python
student = {
    "skills": [
        "React",
        "Python",
        "JavaScript"
    ]
}
```

Access first skill:

```python
print(student["skills"][0])
```

Loop through skills:

```python
for skill in student["skills"]:
    print(skill)
```

---

# Data Structure Comparison

| Feature            | List | Tuple | Set | Dictionary |
| ------------------ | ---- | ----- | --- | ---------- |
| Ordered            | ✅    | ✅     | ❌   | ✅          |
| Mutable            | ✅    | ❌     | ✅   | ✅          |
| Duplicates Allowed | ✅    | ✅     | ❌   | Keys ❌     |
| Indexing           | ✅    | ✅     | ❌   | By Key     |

---

# AI Connection

These data structures are heavily used in AI applications.

* **List** → Conversation history, documents, search results
* **Tuple** → Fixed coordinates, image size, configuration values
* **Set** → Remove duplicate keywords, emails, or tags
* **Dictionary** → JSON responses, API data, LLM messages, user profiles

Example:

```python
message = {
    "role": "user",
    "content": "Explain Python."
}

messages = [
    message
]
```

---

# Key Takeaways

* **List** → Use when data changes frequently.
* **Tuple** → Use when data should remain fixed.
* **Set** → Use when only unique values matter.
* **Dictionary** → Use when data has meaningful labels (keys).

---

# Interview Questions

1. What is the difference between a List and a Tuple?
2. Why are Tuples immutable?
3. When would you use a Set?
4. Why don't Sets support indexing?
5. What is the difference between `count()` and `index()` in Tuples?
6. What is the difference between a List and a Dictionary?
7. What are `keys()`, `values()`, and `items()`?
8. What is a nested dictionary?
9. Why are dictionaries commonly used with JSON and APIs?
10. When should you use `get()` instead of square bracket (`[]`) access?

---

# Summary

* Learned Tuples, Sets, and Dictionaries.
* Practiced nested dictionaries and lists.
* Understood key-value pairs and safe data access.
* Built a strong foundation for working with JSON, REST APIs, and AI applications.
