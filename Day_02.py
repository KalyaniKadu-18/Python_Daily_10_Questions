# 1. Even or Odd
# n = int(input("Enter number: "))
# if n % 2 == 0:
#     print("Even")
# else:
#     print("Odd")
    
# 2. Factorial
# n = int(input("Enter num: "))
# fact = 1
# for i in range(1,n+1):
#     fact = fact * i
# print(fact)

# 3. Sum of Digits
# n = int(input("Enter num: "))
# sum = 0
# while n > 0:
#     digit = n % 10
#     sum = sum + digit
#     n //= 10
# print(sum)    

# 4.Largest Element
# l1 = list(map(int, ( input("Enter list elements: ").split())))
# large = 0
# for i in l1:
#     if i > large:
#         large = i
# print(large)

#Optimal solution
# a = list(map(int,(input("Enter list elements: ").split())))
# a = list(set(a))
# a.sort()
# print(a[len(a)-2]) 

# 5. Second Smallest
# small = float('inf')
# secSmall = float('inf')
# for i in l:
#     if i < small:
#         secSmall = small
#         small = i
#     elif i < secSmall and i != small:
#         secSmall = i 
# print(secSmall)

# Optimal solution
# l = list(map(int,(input("Enter list elements: ").split())))
# l.sort()
# print(l[1])

#6. Count Words
# string = "I am Kalyani Ram Kadu"
# count = 0
# str = string.split()
# print(len(str))

#7. Reverse String
# str = "Kalyani"
# rev = str[::-1]
# print(rev)

# str = "Kalyani"
# rev = ""
# for ch in str:
#     rev = ch + rev
# print(rev)    

#8. Anagram
# s1 = "silent"
# s2 = "listen"
# if len(s1) == len(s2):
#     for i in s1:
#         if s1.count(i) != s2.count(i):
#             print("Not anagram")
#             break
#     else:
#         print("Anagram")
# else:
#     print("Not anagram")            

# Optimal solution
# s1 = "silent"
# s2 = "listen"
# if sorted(s1) == sorted(s2):
#     print("Anagram")
# else:
#     print("Not Anagram")

#Q10. Check Unique Characters
# str = 'python'
# unique = []
# for i in str:
#     if i not in unique:
#         unique.append(i)
#     else:
#         print("Duplicate characters found")
#         break
# else:
#     print("All characters are unique")    

