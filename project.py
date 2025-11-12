# Variables in python

#Multiple Assignment
#You can assign multiple variables in one line:

#a, b, c = 1, 2, 3
#print(a, b, c)  # 1 2 3

#Variable Naming Rules

#Must start with a letter or underscore (_)

#Cannot start with a number

#Can contain letters, numbers, and underscores

#Case-sensitive: age ≠ Age

#Cannot be a reserved keyword like if, for, while, class, etc.

#✅ Examples of valid names:

#_name = "Python"
#user1 = "Ashokdad"
#age_25 = 25


#❌ Examples of invalid names:

#1name = "No"      # starts with a number
#for = 10          # 'for' is a keyword
#my-name = "Error" # contains '-'

#LIST================           1)A list can store multiple values in a single variable

#import array
#li=[3,5,6,3,8,9]   #2)In short: A list is like a container that can hold multiple items.

#li=[[1],[2,3],5,6]   # Nested list (list inside a list)
#print(li)          # Mutable – you can change, add, or remove elements.

#x=li.copy()
#print(x)

#li.append(7)
#print(li)

#li.clear()
#print(li)

#li.pop(1)
#print(li)

#li.reverse()
#print(li)

#li.insert(1,55)
#print(li)

#li.sort()
#print(li)

#li.remove(3)
#print(li)

#a=[55,66,77]
#print(a)

#li.extend(a)
#print(li)

#print(li.index(9))

#TUPLE=======

#tu=(3,5,7,6,9,2,6,6)

#print(tu)
#print(tu.count(6))
#print(tu.index(5))

#SETS IN PYTHON======
#1) A set is a collection of unique and unordered items.
#2) Mutable → ✅ you can add or remove elements.
#3) Unordered → ❌ items don’t have a fixed position (no indexing like lists/tuples).
#4) Unique elements → duplicates are automatically removed.

#st={12,3,2,5,6,9}    # does not accept in duplicate values & print the assigning order
#a={34,3,2,5,19,6}

#print(st)
#print(type(st))

#st.add(34)
#print(st)

#st.clear()
#print(st)

#sk=st.copy()
#print(sk)

#st.pop()
#print(st)

#b=st.difference(a)
#print(b)

#st.difference_update(a)
#print(st)

#st.discard(12)      #Remove the specified item
#print(st)

#q=st.intersection(a)
#print(q)            #Returns a set, that is the intersection of two other sets

#st.intersection_update(a)
#print(st)

#v={99,88,77,66}
#d=st.isdisjoint(v)      #Returns whether two sets have a intersection or not
#print(d)

#b={99,66,77,88}
#f=v.issubset(b)        #Returns whether another set contains this set or not
#print(f)

#z = v.issuperset(b)  # Returns whether this set contains another set or not
#print(z)

#zt = st.symmetric_difference(a)
#print(zt)           #Returns a set with the symmetric differences of two sets

#st.symmetric_difference_update(a)
#print(st)

#z = st.union(a)
#print(z)        #Return a set containing the union of sets

#Dictionary in python=====

#key is immutable number

#data={1:"kiran",2:"koti",3:"guntur"}
#print(data)
#print(data[2])

#function in python Dictionary==

#print(data.pop(3))

#print(data.get(4))
#print(data.get(4,"none of the above"))

#keys=['na','mk','Dk','ak']
#values=['python','java','c','c++']
#gmail=dict(zip(keys,values))
#print(gmail)

#gmail['kotha']='hart'      #Adding the new value in Dictionary
#print(gmail)

#del gmail['kotha']         #Deleteing the values in Dictionary
#print(gmail)

#MORE VARIABLES IN PYTHON==============

#na='kothapalli'
#print(id(na))

#a=32
#print(id(a))
     #one value different containers in value does not change the ip address
#b=32
#print(id(b))

#DATATYPES IN PYTHON======

#1)NUMERIC
#a=2             #int
#print(type(a))
#b=2.23          #float
#print(type(b))
#c=2+3j          #complex
#print(c)
#print(type(c))

#a=2
#v=3             #boolean
#print(a<b)
#print(a>b)

#li=[1,2,3,4,5,6]   #List
#print(type(li))
#ls=(2,3,5,'ak',6)  #Tuple
#print(type(ls))
#la={2,4,5,'dk','sk'}   #Sets
#print(type(la))
#di={2:'mk',4:'yk',5:'kl'}  #dictionary
#print(type(di))
#s='kotha'
#print(type(s))

#print(list(range(10))) #Range

#OPERATORS IN PYTHON=========

#a=10
#b=20
#print(a+b)
#print(a-b)
#print(a*b)
#print(a%b)
#print(a//b)

#print(a<=5)
#print(a>=5)
#print(a==10)
#print(a<12 and b>15)
#print(a<12 and b>25)
#print(a<12 or b>25)
#print(a<8 or b>25)

#NUMBER SYSTEM CONVERSION =====

#print(bin(25))
#print(hex(25))
#print(oct(25))

#print(0b11001)
#print(0x19)
#print(0o31)

#PROBLEMS======

#a=15
#b=12
#x=(a//4+b**3)<2000 and (b%4!=0)
#print(x)


#BITWISE OPERATOR========
#Compliment(~)tilde
#print(~12)

#print(12&13)  #And operation
#print(12|13)  #OR  operation
#print(12^13)  #XOR operation
#print(23<<2)  #Left Shift
#print(23>>2)  #Right shift

#IMPORT MATH FUNCTION========

#import math
#print(int(math.sqrt(25))) #Squer function
#print(math.floor(2.8))   #decrement the value
#print(math.ceil(2.6))    #increment the value
#print(2**3)
#print(math.pow(3,2))     #power function
#print(math.pi)          # pi value
#print(math.e)           # epsilon

#PROBLEMS=====

#print(7<<2)
#print(125|265)
#print(652^125)
#print((288<<2)>>(26//6))

#SWAP TWO VARIABLES IN PYTHON=======

#a=3
#b=4
#a,b=b,a     #Methord one
#print(a)
#print(b)

#c=a
#a=b
#b=c             #Methord two
#print(a)
#print(b)

#a=a+b
#b=a-b
#a=a-b           #Methord three
#print(a)
#print(b)

#a=a^b
#b=a^b             #Methord four
#a=a^b
#print(a)
#print(b)

#USER INPUT IN PYTHON======

#ak=input("Enter the number is= ")
#print(type(ak))         #this method is  str formate

#ak=int(input("Enter the number is="))
#print(type(ak))
#sk=int(input("Enter the input is= "))
#c=ak+sk
#print(c)

#rr=eval(input("enter char= "))
#print(rr)

#PROBLES=====
#1)
#kk=int(input("Enter Number is "))
#k=kk**3                                #Roule one
#print(k)

#import math
#k=int(input("enter is = "))            #Roule two
#print(int(math.pow(k,3)))

# IF ELIF ELSE NESTED IF ======

#if True:
#    print("the number is Even")        # if
#if False:
#    print("this number is odd")
#print("Bye")

#x=3
#r=x%2
#if r==0:                           # if else
#    print("this is Even number")
#else:
#    print("this is odd number")

#r=4
#if r%2==0:
#    print("Hello")
#    if r>5:                     # Nested if
#        print("Chastisement")
#    else:
#        print("Chachiporaa Ashok kothapalli")
#else:
#    print("hey")

#x=4
#if x==1:
#   print("Hi")
#elif x==2:
#    print("hello")      # elif
#elif x==3:
#    print("hey")
#elif x==4:
#    print("guys")

#PROBLEMS========
#1)
#x=4
#if x%2==0:
#    print("this Number is positive")
#else:
#    print("this Number is Negative")

#2)

#ll=int(input("Enter Number : "))
#kk=int(input("Enter the Next Number : "))
#jk=int(input("Enter the Next Number : "))
#li=[ll,kk,jk]
#print(li)
#print(max(li))

#While loop=======

#i=1
#while i<=5:
#    print("Hi")
#    i+=1

#i=1
#j=1
#while i<=5:
#    print("Telusuko")
#    while j<=4:                 # Nested while loop
#        print("Teliyadhu")
#        j+=1
#    i-=1

#i=1
#while i<=5:
#    print("telusuko",end=" ")
#    j=1
#    while j<=4:
#        print("Rock",end=" ")       # ensilage the value inside j-value
#        j+=1
#    i+=1
#    print()

#PROBLEMS========

#1)
#i=1
#while i<=100:
#    if (i%3)and(i%5):
#        print(i)
#    i+=1

#2)
#i=1
#while i<=4:
#    print("# # # # #")
#    i+=1

#FOR LOOP IN PYTHON======

#L=['NA',2,5,4,9]
#for i in L:            # type=1
#    print(i)

#l='NAVEEN'
#for i in l:            # type=2
#    print(i)

#for i in['koti','ashu']:    # type=3
#    print(i)

#for i in range(1,11,1):        # This Methord is starting  value medilvalue is ending and last value is differance value
#    print(i)

#for i in range(1,20):
#    if(i%5==0):             #using if-condintion in for loop
#        print(i)

#PROBLEM======

#1)
#for i in range(1,501):                          #Methord=1
#    if i**2<=501:
#        print(i**2)

#import math                    # Loop through numbers from 1 to 500
#for num in range(1, 501):                           # Methord =2   # Check if the square root is an integer
#    if math.isqrt(num) ** 2 == num:
#        print(num)

#Beak Continue pass ==============

#av=int(input("hi num is: "))
#x=int(input("How many candies in you want= "))
#i=1
#while i<=x:
#    if i>av:
#        print("Out of Stok")
#        break                               #Using Break function
#    print("Candiys")
#    i+=1
#print("Bye")


#for i in range(1,101):
#    if i%3==0:
#        continue                          # Using Continue function
#    print(i)

#print(" ")

#for i in range(1,101):
#    if i%2==0:
#        print(i)            # I Don't Print Odd Numbers
#print("Bye")

#for i in range(1,101):
#    if(i%2!=0):
#        pass                # Using Pass Function
#    else:
#        print(i)
#print("Bye")

#PROBLEMS IN PYTHON ===========

#an=int(input("Please Enter The Number Is : "))
#a,b=0,1
#for i in range(an):                            # Fibonacci Numbers
#    print(a,end=" ")
#    a,b=b,a+b

#n=int(input("Pleas Enter The Number is : "))
#if n>1:
#    for i in range(2,n):
#        if n%i==0:
#            print("This NUmber is Not Prime ")     # Roule=1
#            break
#    else:                                        # To Check the Prime Or Not Number
#        print("Yes it is a Prime Number")
#else:
#    print("Thank you Buddy")


#n=int(input("Pleas Enter the Number is : "))
#a=2
#while n>a:
#    if n%a==0:
#       print("This Number is Not Prime")           # Roule=2
#        break
#    a+=1
#else:
#    print("This Number Is Prime")

# PRINTING PA-TRANCE =============

#for i in range(5):
#    for j in range(5):                      # code=1
#        print("#",end=" ")
#    print()

#for i in range(5):
#    for j in range(i):                      # code=2 methord-1
#        print("#",end=" ")
#    print()

#for i in range(5):
#    for j in range(i+1):                    # code=2, methord-2
#        print("#",end=" ")
#    print()

#for i in range(4):
#    for j in range(4-i):               # code = 3
#        print("#",end=" ")
#    print()

#PROBLEMS ASSIGNMENTS ==========

#for i in range(1,5):
#    print(i,end=" ")
#print()
#for j in range(2,5):
#    print(j,end=" ")           # My Logic Different
#print()
#for s in range(3,5):
#    print(s,end=" ")
#print()
#for k in range(4,5):
#    print(k,end=" ")
#print()

#for i in range(1,5):
#    for j in range(i, 5):           # Using Nested for loop ,AI method
#        print(j, end="")
#    print()

# FOR ELSE IN PYTHON===========

#num=[2,3,4,67,7,25,30]
#for i in num:
#    if i%5==0:
#        print(i)
#        break           #To print the only One value
#else:
#    print("Not Found")

#TYPE CASTING IN PYTHON=====

#typecasting = The Process of converting a value of ine datatype to another
#               (String ,integer, float,boolean)
#                  Explicit vs implicit
#a="kothapalliashok"
#b=70
#c="@gmail.com"
#print(a+str(b)+c)


#PRIME NUMBER===

#num=int(input("Enter The Number is = "))
#for i in range(2,num):
#    if num%i==0:
#        print("THis Number Is Not Prime Number")
#        break
#else:
#    print("This Number Is Prime Number")

#ARRAYS IN PYTHON===========

#import array as arr
#ar=arr.array('i',[2,4,5,6,7,8])
#print(ar)

#from array import*

#ak=array('i',[5,6,7,3,9,8])
#print(ak)

#kk=array('f',[2.5,5.5,7.5])
#print(kk)

#NEW ARRAY===
#from array import*
#dk=array('i',[4,7,9,8,5,6])
#print(dk.buffer_info())
#print(dk)
#newarr=array(dk.typecode,(a*a for a in dk))
#print(newarr)

#for e in newarr:
#    print(e)

#from array import*
#val=array('i',[4,5,6,7,3])          #useing for loop
#for i in range(len(val)):
#    print(val[i])

#i=0
#while i<len(val):
#    print(val[i])                      #using while loop
#    i+=1

#val.reverse()
#print(val)

#print(val.index(7))

#val.pop(3)
#print(val)

#print(val.count(3))

#val.append(99)
#print(val)

#QUETIONS IN PYTHON========

#from array import *

# Creating an array of integers
#arr=array('i',[5,2,10,20,9,6]) # Converting to a list to sort, then back to array
#li=array('i',sorted(arr))
#print(li)


#import math as m
#i=int(input("Enter the Number is : "))  # factorial()
#print(m.factorial(i))

# INSERTING ELEMENT IN ARRAY SEARCHIN ELEMENT IN ARRAY=====

#from array import*
#al=array('i',[])                               #User input in array
#n=int(input("Enter The length of Array : "))
#for i in range(n):
#    x=int(input("Please Enter the Numbers : "))
#    al.append(x)
#print(al)

#val=int(input("please enter the value search:"))
#k=0
#for e in al:
#    if e==val:                                      # Searching the value
#        print(k)
#        break
#    k+=1

#Creating ways of numpy===========
#from numpy import*
#ae=array([[1,2,3,4,5,6],[3,5,4,2,4,5]])
#print(ae)

#Different ways of creating array in Numpy======

from numpy import*
#ar=array([1,2,3,4,5],float)
#print(ar.dtype)
#print(ar)

#ar=zeros(5,int)
#print(ar)

#arr=ones(5,int)
#print(arr)

#ar=linspace(1,16,5)
#print(ar)

#rr=logspace(1,4,5)
#print(rr)

#rr=arange(1,18,2)
#print(rr)

#COPYING ARRAYS IN PYTHON===============

#from numpy import*

#arr=array([1,2,3,4,5])
#print(arr)
#print(sin(arr))
#print(cos(arr))
#print(tan(arr))
#print(log(arr))
#print(sum(arr))
#print(min(arr))
#print(max(arr))
#print(sqrt(arr))

#arr=array([1,2,3,4,5])
#ar=arr+5
#print(ar)

#ar=array([1,2,3,4,5])
#ar1=array([6,1,9,3,2])
#print(concatenate([ar,ar1]))       #using concatenate() method

#ar=array([1,2,3,4,5])
#ar1=ar.view()                      #using view() show the address
#print(ar1)
#print(id(ar1))

#ar=array([1,2,3,4,5])
#ar1=ar.view()
#ar1=ar.copy()          #Deep copy
#ar[1]=9                # shallow copy
#print(ar)
#print(ar1)
#print(id(ar))
#print(id(ar1))

# WORK WITH MATRIX IN PYTHON================

from array import*
from numpy import*

#ar=array([
#    [1,2,3,4],
#    [4,5,6,7]
#])
#print(ar)
#print(ar.ndim)         #Attribuets*
#print(ar.shape)
#print(ar.size)


#ar1=ar.flatten()           #function=1
#print(ar1)
#ar2=ar1.reshape(4,2)       #funtion=2
#print(ar2)

#m=matrix(ar)
#m=matrix('1 2 3 ; 4 8 4; 5 6 7')
#print(m)                           #matrix rows and coloums
#print(diagonal(m))
#print(min(m))
#print(max(m))

#m=matrix('2 4 3  ; 5 7 3 ; 5 6 3')
#m1=matrix('6 7 4 ; 2 5 9 ; 2 9 8')
#m2=m * m1                               #Matrix Multiplecation
#print(m2)








































