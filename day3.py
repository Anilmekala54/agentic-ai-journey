# #condition loops

# person_age=int(input("Enter your age:"))
# if person_age>=18:
#     print("you are eligible for voting")
# else:
#     print("you are not eligible for voting")
    
    
# user_password=input("Enter your password:")
# if user_password == "python123":
#     print("your login is successful")
# else:
#     print("invalid password")
    
    
# student_marks=int(input("Enter your marks:"))
# if student_marks>=90:
#     print("your grade is A")
# elif student_marks>=75:
#     print("your grade is B")
# elif student_marks>=50:
#     print("your grade is C")

# else:
#     print("your grade is F")
    
    
# person_age=45
# has_ticket=False
# if person_age>=18 and has_ticket:
#     print("you are eligible for entry")
# else:
#     print("you are not eligible for entry")
    
# student_age=14
# with_parents=True
# if student_age >= 18 or with_parents:
#     print("you are eligible for entry")
# else: 
#     print("you are not eligible for entry")
    
    
for i in range(10):
    print("python")
for i in range(1,11):
    print(i)
for i in range(10,0,-1):
    print(i)
    
for i in range(2,12,2):
    print(i)
for i in range(10,0,-1):
    print(i)
for i in range(5,35,5):
    print(i)
    
for i in range(1,6):
    print(i*2)
for i in range(1,6):
    print(i*5)
    
for i in range(1,6):
    print(i*5)
for i in range(1,6):
    print(i*i)


# Sum of numbers
# Even/odd filtering
# Counting
# Maximum and minimum
# Multiplication tables

# arr = [1,2,3,4,5,6,7,8,9,10]
# sum =0
# for i in arr:
#     sum += arr[i-1]
# print("Sum of numbers:",sum)

# for i in arr:
#     if i%2==0:
#         print(i,"is even")
#     else:
#         print(i,"is odd")
# count=0
# while count<=10:
   
#     print(count)
#     count+=1
# max_num=max(arr)
# min_num=min(arr)
# print("Maximum number:",max_num)
# print("Minimum number:",min_num)
# fact=5
# for i in arr:
#     print(f"{fact} * {i}= {fact*i}")


arr1 = [90,40,10,50,30] 
max_num=arr1[0]
min_num=arr1[0]
for i in range(len(arr1)):
    if arr1[i]>max_num:
        max_num=arr1[i]
    if arr1[i]<min_num:
        min_num=arr1[i]
print("Maximum number:",max_num)
print("Minimum number:",min_num)


arr = [12, 45, 2, 89, 34, 100, 67]
max=arr[0]
min=arr[0]
for i in arr:
    if i>max:
        max=i
    if i<min:
        min=i
print("Maximum number:",max)
print("Minimum number:",min)
print(arr)

arr = [12, 45, 2, 89, 34, 100, 67]


for i in range(len(arr)):
   for j in range(i):
       if arr[i] < arr[j]:
           arr[i],arr[j]=arr[j],arr[i]
print("Sorted array:",arr)
print("Maximum number:",arr[-1])
print("Minimum number:",arr[0])
print("second largest number:",arr[-2])

# Maximum
# ✅ Minimum
# ✅ Count even numbers
# ✅ Count odd numbers
# ✅ Sum of all numbers
# ✅ Average of all numbers


arr = [12, 45, 2, 89, 34, 100, 67]
max_num=arr[0]
min_num=arr[0]
even_count=0
odd_count=0
sum=0
for i in arr:
    sum+=i
    if i>max_num:
        max_num=i
    if i<min_num:
        min_num=i
    if i%2==0:
        even_count+=1
    else:
        odd_count+=1
average=sum/len(arr)
print("Maximum number:",max_num)
print("Minimum number:",min_num)
print("Count of even numbers:",even_count)
print("Count of odd numbers:",odd_count)
print("Sum of all numbers:",sum)
print("Average of all numbers:",average)    
    
arr = [12, 45, 2, 89, 34, 100, 67]
for i in range(len(arr)):
    print(arr[-i-1])
print(arr[-i-1])

arr = [10, 20, 30, 40]
reversed_arr = []
for i in range(len(arr)):
    reversed_arr.append(arr[-i-1])
print("Reversed array:",reversed_arr)

  
    

