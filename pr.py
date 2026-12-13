# 1. Print numbers from 1 to 10 using a for loop.
# 2. Print numbers from 10 to 1 in reverse order.
# 3. Print all even numbers from 1 to 50.
# 4. Print all odd numbers from 1 to 50.
# 5. Print the multiplication table of any number entered by the user.
# 6. Calculate the sum of numbers from 1 to N.
# 7. Print the square of numbers from 1 to 10.
# 8. Count how many numbers are divisible by 5 between 1 and 100.
# Level 2: Intermediate
# 9. Find the factorial of a number.
# 10. Check whether a number is prime or not.
# 11. Print the Fibonacci series up to N terms.
# 12. Reverse a given number.
# 13. Count the digits in a given number.
# 14. Calculate the sum of digits of a number.
# 15. Check whether a number is a palindrome.

# Level 3: Logic Building
# 17. Check whether a number is an Armstrong number.
# 18. Find the HCF of two numbers using a loop.
# 19. Find the largest digit in a given number.
# 20. Print all prime numbers between 1 and 100.






# # 1. Print numbers from 1 to 10 using a for loop.
# n=10
# for i in range(1,n+1):
#     print(i)


# # 2. Print numbers from 10 to 1 in reverse order.
# n=10
# for i in range(n,0,-1):
#     print(i)

# # 3. Print all even numbers from 1 to 50.
# n=50
# for i in range(1,n+1):
#     if i%2==0:
#      print(i)


# # 4. Print all odd numbers from 1 to 50.
# n=50
# for i in range(1,n+1):
#     if i%2!=0:
#      print(i)



# # 5. Print the multiplication table of any number entered by the user.
# n=int(input(" ENTER A NUMBER N"))
# for i in range(n,n*10+1,n):
#     print(i)


# # 6. Calculate the sum of numbers from 1 to N.
# n=int(input("ENTER A NUMBER"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(sum)

# # 7. Print the square of numbers from 1 to 10.
# n=10

# for i in range(1,n+1):
#     print(i*i)
    

# # 8. Count how many numbers are divisible by 5 between 1 and 100.
# n=100
# count=0
# for i in range(1,n+1):
#     if i%5==0:
#         count=count+1
# print(count)


# # 9. Find the factorial of a number.
# a=int(input("ENTER A NUMBER"))
# fact=1
# for i in range(1,a+1):
#     fact=fact*i
# print(fact)

# # 10. Check whether a number is prime or not.
# a=int(input("ENTER A NUMBER "))
# count=0
# for i in range(1,a+1):
#     if a%i==0:
#         count=count+1
# if count==2:
#     print("PRIME NUMBER")
# else:
#     print("COMPOSITE NUMBER")



# 

# # 11. Print the Fibonacci series up to N terms.
# k=int(input("ENTER A NUMBER N"))
# a=0
# b=1
# for i in range(1,k+1): 
#   print(a)
#   c=a+b
#   a=b
#   b=c 
  

# # 12. Reverse a given number.
# a=int(input(" ENTER A NUMBER N"))
# last=0
# rev=0
# for i in range(len(str(a))):
#  last=a%10
#  a=a//10
#  rev=rev*10+last
# print(rev)


# # 13. Count the digits in a given number.
# a=int(input("ENTER A NUMBER N"))
# count=0
# last=0
# for i in range(len(str(a))):
#     last=a%10
  
#     a=a//10
#     count=count+1
# print(count)  
    

#  # 14. Calculate the sum of digits of a number.
# a=int(input(" ENTER A NUMBER N"))
# last=0
# sum=0
# for i in range(len(str(a))):
#  last=a%10
#  a=a//10
#  sum=sum+last
# print(sum)



# #  15. Check whether a number is a palindrome.
# a=int(input(" ENTER A NUMBER N"))
# last=0
# c=a
# rev=0
# for i in range(len(str(a))):
#  last=a%10
#  a=a//10
#  rev=rev*10+last
# if rev==c: 
#   print("PALIDROME") 
# else:
#  print(" NOT PALIDROME")


# # 17. Check whether a number is an Armstrong number.
# a=int(input("ENTER A NUMBER N"))
# b=a
# last=0
# cube=0
# sum=0
# p=len(str(a))
# for i in range(p):
#     last=a%10
#     sum=sum+last**p
#     a=a//10


# if b==sum:
#     print(" ARMGSTONE NUMBER")
# else:
#     print(" NOT ARMGSTONE NUMBER")


# # 18. Find the HCF of two numbers using a loop.
# a=int(input("ENTER A NUMBER"))
# b=int(input("ENTER A NUMBER"))
# hcf =0
# for i in range(1,a+1):
#     if a%i==0 and b%i==0:
#         hcf=i
# print(hcf)
   


# # 19. Find the largest digit in a given number.
# a=int(input("ENTER A NUMBER N   "))
# last=0
# largest=0
# for i in range(len(str(a))):
#     last=a%10
  
    
#     if largest<last:
#         largest=last
#         a=a//10
#         print (largest)



# 20. Print all prime numbers between 1 and 100.
a=100
count=0
for i in range(1,a+1):
    if i%i==0:
        count=count+1
        if count==2:
            print(" prime number ")

