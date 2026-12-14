##                                     #while loop  and for loop :------------------   
# for loop is based on knowing a condition 
# for loop is based  a condition
# n=int(input("ENTER A N NUMBER"))
# sum=0
# last=0
# while n>0:
#     last=n%10
#     sum=sum+last
#     n=n//10
# print(sum)
    
 

# n=int(input("ENTER A NUMBER N:-"))
# a=n
# rev=0
# last=0
# while n>0:
#    last=n%10
#    rev=rev*10+last
#    n=n//10
# if a==rev:
#     print("PALIDROME")
# else:
#     print(" NOT PALIDROME")

# digit count of a number 

# n=int(input("ENTER A NUMBER N:-"))
# count=0
# rev=0
# last=0
# while n>0:
#    last=n%10
#    count=count+1
   
#    n=n//10
# print(count)
# n=int(input("ENTER A NUMBER N:-"))
# count=0
# rev=0
# last=0
# while n>0:
#    last=n%10
#    count=count+1
   
#    n=n//10
# print(count)

# print(count)

    

# # reverse palidrome number 

# n=int(input("ENTER A N NUMBER :---"))
# a=n
# rev=0
# last=0
# while n>0:
#     last=n%10
#     rev=rev*10+last
#     n=n//10
# if a==rev:
#     print("PALIDROME")
# else:
#     print("NOT PALIDROME")


#              practise question 14/12/2026



# count the spicial charchters 

# n=input("ENTER A MASSAGE:--")
# count=0
# for i in n :
#     if i in "@ # $ % ^ & * ( ) : > < , . ? / ~ ` " :
#      count=count+1
# print(count)



n=int(input("ENTER A NUMBER N"))
prod=1
for i in range (1,n+1):
    if i%2!=0:
        prod=prod*i
        
print(prod)


