#PROBLEMS QUEZ QUETIONS;

#1) num=[25,36,95,14,12,26]
#del num[2:5]
#print(num)

#2) a=15
#b=12
#print((a//4+b**3)<2000 and (b%4!=0))

#3)print(7<<2)

#4)print(125|265)

#5)print(125^652)

#6)print((288<<2)>>(26//6))

#7)print(list(range(10,21)))

#8)d={'hey':'hello','bye':'boom','by':'boom'}

#print(d)
#print(d.keys())
#print(d.values())
#name="Telusuko"
#print(name[-3])

#9)SWAP TWO VARIABLES======

#ONE METHOD=1
#a=2
#b=3
#temp=a
#a=b
#b=temp
#print(a)
#print(b)

# METHOD=2

#a=34
#b=12
#a=a+b
#a=a-b
#b=a-b

#print(a)
#print(b)

#METHOD=3

#a=12
#b=14
#a,b=b,a
#print(a)
#print(b)

#10)find the qube number===
#x=int(input("Enter The Number is :"))
#print(x**3)

import math
#y=int(input("Enter the Number is : "))
#c=pow(y,3)
#print(c)

#11)
#x=int(input("Enter The Number is:"))
#if x%2==0:
#    print("This NUmber is +ve")
#else:
#    print("This Number is -ve")

#12)
#a=int(input("ENTER THE NUMBER is:"))
#b=int(input("Enter the Second NUmber:"))
#c=int(input("Enter the Number: "))
#list=[a,b,c]
#print(list)
#print(max(list))

#13)Skip the divisible by 3 and 5
#x=1
#while x<=100:
#    if x%3 and x%5:
#        print(x)
#    x=x+1

#14)
#x=1
#while x<=4:
#    print("# # # # #")
#    x=x+1

#15)
#x=int(input("Enter the number is : "))
#for i in range(1,x):                       #methord = 1
#    if i**2<=x:
#        print(i**2)

#for i in range(1,501):
#    if (i**0.5)%1==0:                     #methord = 2
#       print(i)

#16)Fibonacci series=====

#an=int(input("Entere : "))
#a,b=0,1
#c=int(input("enter : "))
#for i in range(an):
#    if c>an:
#        print(a,end=" ")
#    a,b=b,a+b

#16)Prime or Not==================================

#n=int(input("Enter the Number: "))
#if n>1:
#    for i in range(2,int(n**0.5)+1):
#        if n%i==0:                                 #role=1
#            print("No it is Not Prime NUmber")
#            break
#    else:
#        print("Yes it is a Prime Number")
#else:
#    print("Thank you Buddy")

#import math as m
#n=int(input("Enter: "))
#if n>1:
#    for i in range(2,int(m.sqrt(n)+1)):        #role=2
#        if n%i==0:
#            print("NO Prime")
#            break
#    else:
#        print("Yes prime")
#else:
#    print("Thank you")

#import math as m
#sa=int(input("Enter :"))
#e=2
#while e<int(m.sqrt(sa)+1):         #Role=3
#    if sa%e==0:
#        print("No print")
#        break
#    e+=1
#else:
#   print("Yes prime")

#17)Printing Pattran========

#for i in range(1,5):
#    for j in range(i,5):
#        print(j,end=" ")
#    print()

#18)

#strs='ABCD'
#strs1='PQR'
#for i in range(4):
#    print(strs[:i+1]+strs1[i:])
#print()

#19) Array Shorting==

#from array import *
#va=list(map(int,input("enter :").split()))      #User input ==
#val=array('i',va)
#val.reverse()
#print(val)

#20) Factorial =======

#import math as m
#s=int(input("Enter the Number: "))
#i=1
#while i<s:
#    i=m.factorial(s)               #Role=1
#    print(i)
#    i+=1


#n=int(input("Enter: "))
#a=1
#for  i in range(1,n+1):             #Role=2
#    a=a*i
#print(a)

#21)Arrays=====

#from array import*
#arr=array('i',[])
#n=int(input("Enter the length of The Array: "))
#for i in range(n):
#    val=int(input("Enter The values: "))           # user inputs
#    arr.append(val)
#print(arr)

#a=0
#for s in arr:
#    if s==val:
#        print(a)                       #role=1
#        break
#    a+=1

#print(arr.index(val))                  #Function  role=2

#22) ARRAY CONCEPTS problem=====================

#from array import*
#ar1=array('i',[])
#ar2=array('i',[])
#n=int(input("enter the lenth is :"))
#e=int(input("Enter : "))
#for i in range(n):                          # Take a user input add the two arrays
#    ar=int(input("Enter the Numbers is : "))
#    ar1.append(ar)
#for j in range(e):
#    aa=int(input("enter the numbers : "))
#    ar2.append(aa)
#print(ar2)
#print(ar1)
#result=[]
#for j in range(len(ar1)):
#    result.append(ar1[j]+ar2[j])
#print(result)

#ar=[]
#n=int(input("Enter the Range is :"))       # using while loop take user input
#k=1
#while k<n:
#    m=int(input("Enter the Number : "))
#    ar.append(m)
#    k+=1
#print(ar)

#23)

#from array import*
#from numpy import*
#ar=array([3,4,5,2,])
#print(ar)
#print(max(ar))         #in-built function

#ass=ar[0]
#for i in ar:
#    if i>ass:           # dose not in-built function
#        ass=i
#print(ass)

#24)2D array problem===

from array import*
from numpy import*
#ar=matrix('5 5 9  ; 6 3 2  ; 4 2 8 ')
#ar1=matrix('2 3 4  ; 5 4 6  ; 5 2 4 ')     #Multiplecation using = '*'  Role=1
#ar3=ar * ar1
#print(ar3)

# Matrix Multiplication using 2D Array and Loops

# Input matrix dimensions
rows_A = int(input("Enter number of rows in Matrix A: "))
cols_A = int(input("Enter number of columns in Matrix A: "))
rows_B = int(input("Enter number of rows in Matrix B: "))
cols_B = int(input("Enter number of columns in Matrix B: "))

# Check if multiplication is possible
if cols_A != rows_B:
    print("Matrix multiplication not possible!")
else:
    # Create first matrix A
    print("Enter elements of Matrix A:")
    A = []
    for i in range(rows_A):
        row = []
        for j in range(cols_A):
            val = int(input(f"A[{i}][{j}]: "))              #role=2
            row.append(val)
        A.append(row)

    # Create second matrix B
    print("Enter elements of Matrix B:")
    B = []
    for i in range(rows_B):
        row = []
        for j in range(cols_B):
            val = int(input(f"B[{i}][{j}]: "))
            row.append(val)
        B.append(row)

    # Create result matrix C with zeros
    C = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    # Multiply matrices
    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                C[i][j] += A[i][k] * B[k][j]

    # Display result
    print("\nResultant Matrix (A × B):")
    for row in C:
        print(row)




































































