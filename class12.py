QUS1>   print the sum  of all even number and odd number sepretally  and give the sum of both in seprate formet
n=int( input( " ENTER A N  NUMBER "))
sumodd=0
sumeven=0
for i in range(1,n+1):
    if i%2==0:
        sumeven=sumeven+i
    else:
        sumodd=sumodd +i

print(f" the sum of odd number is {sumodd}" )
print(f" the sum of  evean number is {sumeven}")


#  qus 2 print a number that divisible by 3 or 5

a=int(input("ENTRER A N NUMBER"))

for i in range( 1,a+1):
    if i%3==0 or i%5==0:
        print( i )

# qus .3  print all the factor of a number

a=int(input( " ENTER A NUMBER N"))
for i in range ( 1,a+1):
    if a%i==0:
        print(i)
      # qus 4>> find the largest among N numbers tAKE N number as input and determine the largest number among them
n=int(input(" ENTER  N "))
a=int(input(" ENTER A LARGGEST NUMBER "))

for i in range ( 1,n+1):
    k=int(input("ENTER A NUMBER"))
    if k>=a:
        print(" largest number ")

  
#  qus 5 >>  cheak perfect number 
#  take an integers N as input and cheak whether it is a perfect number a perfect number is a number whose proper factors add up to the number itself
a=int(input( " ENTER A NUMBER N"))
sum=0
for i in range ( 1,a):
    if a%i==0:
        sum=sum+i
if sum==a:
    print("perfect number")
else:
    print(" not a perfect number")

  # qus 6 >> find the largest among N numbers tAKE N number as input and determine the largest number among them
n=int(input(" ENTER  N "))
a=int(input(" ENTER A SMALLEST  NUMBER "))

for i in range ( 1,n+1):
    k=int(input("ENTER A NUMBER"))
    if k<=a:
        print(" SMALLEST  NUMBER ")
    
    



    
       
