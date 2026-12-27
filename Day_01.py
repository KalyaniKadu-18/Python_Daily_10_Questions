# 1. Reverse a Number
# n = int(input("Enter number"))
# rev = 0
# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n //10
# print(rev)

#2. Palindrome Number
# n = int(input("Enter number"))
# rev = 0
# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n//10
#     if n == rev:
#         print("Number is Palindrome")
#     else:
#         print("Not palindrome")
        
#3. Prime Numbers        
# n = int(input("Enter number: "))
# if n <= 1:
#     print("Not prime")
# else:
#     for i in range(2,n):
#         if n % i == 0:
#             print("Not Prime")
#             break
#     else:
#        print("Prime")

# 4. Find the Second Largest Element
# list = [1,2,6,3,8,4,9]
# large = 0
# secLarge = 0
# for i in list:
#     if i > large:
#         secLarge = large
#         large = i
# print(secLarge)

# 5. Count Vowels
# string = "programming"
# vowels = "AEIOUaeiou"
# count = 0
# for ch in string:
#     if ch in vowels:
#         count+=1
# print(count)

# 6. Remove Duplicates
# list = [2,3,5,2,5,2,5,6,7,4,8]
# unique = []
# for i in list:
#     if i not in unique:
#         unique.append(i)
# print(unique)        

# 7. Fibonacci Series
# n = int(input("Enter number"))
# a = 0
# b = 1
# for i in range(n):
#     print(a, end=" ")
#     c = a + b
#     a = b 
#     b = c

# 8. Character Frequency
# string = "hello"
# freq = {}
# for i in string:
#     if i in freq:
#         freq[i] += 1
#     else:
#         freq[i] = 1
# print(freq)

# #Q9. Armstrong Number
# n = int(input("Enter number: "))
# temp = n
# total = 0 
# digit = len(str(n))

# while temp > 0:
#     rem = temp % 10
#     total += rem**digit
#     temp //= 10
    
# if total == n:
#         print("Armstrong")
# else:
#         print("Not armstrong")

# Q10. Find Common Elements
# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]
# common = []
# for i in a:
#     if i in b:
#         common.append(i)
# print(common)        
    
# Sum of digits
# n = int(input("Enter num: "))
# sum = 0
# while n > 0:
#     digit = n % 10
#     sum = sum + digit
#     n //= 10
# print(sum)        