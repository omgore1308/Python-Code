# Prime numbers

# num = int(input("Enter the number : "))


# if num <= 1:
#     print("Not Prime")

# else:
#     for i in range(2,num):
#         if num % i == 0:
#          print("Not Prime")
#          break

#     else:
#         print("Prime")
                 


# find largest number in list

# numbers = [18,15,12,56,35]

# largest = numbers[0]

# for i in numbers:
#     if i > largest:
#         largest = i

#         print("Largest number :",largest)   




# 3. Palindrome Number: Check whether a given number is 
# a palindrome without converting it into a string.


# num = int(input("Enter the number: "))

# orignal = num
# rev = 0

# while num > 0:
#     rem = num % 10       # extract last digit
#     rev = rev * 10 + rem          # convert number in reverse
#     num = num // 10                # remove last digit

# if orignal == rev:
#     print("number is pallindrome") 

# else:
#     print("Number is not pallindrome")                  
    


# 4. Armstrong Number: Check whether a given number is an Armstrong number.


# num = int(input("Enter the number :"))

# orignal = num
# count = len(str(num))
# sum = 0


# while num > 0:
#     rem = num % 10
#     sum = sum + rem ** count
#     num = num // 10

# if sum == orignal:
#     print("number is Armstrong")

# else:
#     print("Not Armstrong")    




# 5. Fibonacci Series: Print the Fibonacci series up to N terms.

# num = int(input("Enter the terms: "))

# a = 0
# b = 1

# for i in range(0,num):
#     print(a)
#     c = a + b
#     a = b
#     b = c

    
#  Largest of Three Numbers: Accept three numbers and find the largest without using max().

# a = 99
# b = 100
# c = 98

# if a > b and a > c:
#     print("largest number :",a)

# elif b > a and b > c:
#     print("largest number :",b)

# else:
#     print("largest number :",c)        



# 7. Find Second Largest: Find the second-largest element from a list without using sort().

# L = [ 12,35,88,79,90]

# largest = L[0]
# second = L[0]

# for i in L:

#     if i > largest :
#         second = largest
#         largest = i

#     elif i > second and i < largest:
#         second = i


# print("Largest number :",largest)
# print("Second largest number :",second)        



# 8. Remove Duplicates: Remove duplicate elements from a list without using set().

# L = [10, 20, 10, 30, 20, 40]

# new = []


# for i in L:
#     if i in new:
#         pass

#     else:
#         new.append(i)

# print(new)        



# 9. Separate Even and Odd: Create two separate lists containing even and odd numbers from the original list.


# L = [1,2,3,4,5,6,7,8,9,10,11,12]

# Even = []
# Odd = []

# for i in L:
#     if i % 2 == 0:
#         Even.append(i)

#     else:
#         Odd.append(i)    

# print("Even numbers =",Even)
# print("Odd numbers =",Odd)



# 10. Find Missing Number: Find the missing number from a list containing numbers from 1 to N.

# Example: [1, 2, 3, 5, 6]

# Output: 4


# L = [1,2,3,6,7,8,10]

# missing = []

# min = min(L)
# max = max(L)

# for i in range(min,max):
#     if i not in L:
#         missing.append(i)


# print(missing)        




# 11. Find Largest and Smallest: Find the largest and smallest elements from a tuple without using max() and min().

# Example: (45, 12, 89, 23, 5, 67)




# T = (45, 12, 89, 23, 5, 67)

# largest = T[0]
# smallest = T[0]


# for i in T:
#     if i > largest:
        
#         largest = i

#     elif i < smallest:
#         smallest = i
        

# print("Largest Number :",largest)
# print("Smallest Number :",smallest)        




# 12. Count Element Occurrences: Count how many times a particular element appears in a tuple without using the count() method.

# Example: (10, 20, 10, 30, 10, 40)

# Search element: 10

# Output: 3
# Section 4: Set-Based Questions (13–14)



# T = (10,20,30,40,10,50,10,23,20,67,10)

# search = 20

# T2 = ()

# count = 0

# for i in T:
#     if i == search:
#         count += 1
        
#     else:
#         pass

# print(count)



# 13. Find Common Elements: Find common elements between two lists using sets.

#     Example:

# list1 = [10, 20, 30, 40]

# list2 = [30, 40, 50, 60]

# Output: {30, 40}



# list1 = [10, 20, 30, 40]

# list2 = [30, 40, 50, 60]


# S1 = set(list1)
# S2 = set(list2)

# C = S1.intersection(S2)


# print("Comman Elements :",C)