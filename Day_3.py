# 1. Count vowels
# str = "programming"
# vowels = "AEIOUaeiou"
# count = 0
# for i in str:
#     if i in vowels:
#         count += 1
# print(count)

#2. count of each vowel
# str = "programming"
# vowels = "AEIOUaeiou"
# count = {}
# for i in str:
#     if i in vowels:
#         if i in count:
#            count[i] += 1
#         else:
#            count[i] = 1    
# print(count)    

# Frequency of char 
# str = "Hello"   
# freq = {}
# for i in str:
#     if i in freq:
#        freq[i] += 1
#     else:
#        freq[i] = 1  
# print(freq)

#2. Find the largest word
# str = "Myself Kalyani Ramchandra Kadu"
# word = str.split()
# largest = ""
# for i in word:
#    if len(i) > len(largest):
#        largest = i
# print(largest,len(largest))

#4. Palindrome number
# n = int(input("Enter number: "))
# temp = n
# rev = 0
# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n //= 10
# if temp == rev:
#     print("Num is palindrome")
# else:
#     print("Num is not palindrome")

#6. Character frequency
# str = "education"
# freq = {}
# for i in str:
#     if i in freq:
#         freq [i] += 1
#     else:
#         freq [i] = 1
# print(freq)        

#7. Prime numbers:
# n = int(input("Enter num: "))
# if n <= 1:
#     print("Not prime")
# else:
#     for i in range(2,n):
#         if n % i == 0:
#             print("Not prime")
#             break
#     else:
#         print("Prime")

# Prime number between 1-n
# n = int(input("Enter num: "))
# count = 0
# if n <= 1:
#     print("Not prime")
# else:
#     for num in range(2,n+1):
#         for i in range(2,num):
#             if num % i == 0:
#               break
#         else:
#             count += 1
#             print("Num is:" , num)
# print("Total count is :", count)
            