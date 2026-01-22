# a = "sai venkat"
# print(a)
# print(a[8])
# print(a[0:10])
# print(a[0:5:2])
# print(a[-1:-12:-1])

# b = "DAD"
# if (b==b[ : : -1]):
# 	print("It is Palindrome")
# else:
# 	print("It is not Palindrome")

# c = 18
# d = 7.50
# e = "007 format"
# print("c = %d\nd = %.2f\ne = %s"%(c,d,e))
# print("c = {0}\nd = {1}\ne = {2}".format(c,d,e))
# print(f"{c},{d},{e}")

# f = "Hi"
# g = "Venkat"
# print(f+g)
# print(f + ' ' + g)
# print(f * 4)
 
# h = "I am venkat."
# print("venkat" in h)

# s="Gitam"
# s1=s.capitaize()
# print(s1)

# s="GITAM"
# s1=s.casefold()
# print(s1)

# s="GITAM UNIVERSITY"
# s1=s.count("I",0,15)
# print(s1)

# s="GITAM"
# s1=s.center(10,'$')
# print(s1)


# s="GITAᴔM"
# s1=s.encode("UTF-8")
# print(s1)

# s=b'GITA\xe1\xb4\x94M'
# s1=s.decode()
# print(s1)

# s="GITAᴔM"
# s1=s.encode("ASCII",'ignore')
# print(s1)

# s="GITAᴔM"
# s1=s.encode("ASCII",'replace')
# print(s1)

# s="GITAᴔM"
# s1=s.encode("ASCII",'strict')
# print(s1)

# a = "GITAᴔM"
# b = a.encode("ASCII", 'backslashreplace')
# print(b)

# a = "GITAᴔM"
# b = a.encode("ASCII", 'namereplace')
# print(b)

# a = "GITAᴔM"
# b = a.encode("ASCII", 'xmlcharrefreplace')
# print(b)



# s="GITAM UNIVERSITY"
# print(s.endswith("TAM ",0,6))

# s="Git\ta\tm"
# s1=s.expandtabs(10)
# print(s1)

# expr="4**2"
# print("expr isdigit()?",expr.isdigit())
# print("expr isdecimal()?",expr.isdecimal())
# print("expr isnumerical()?",expr.isnumeric())

# a =  "sai venkat"
# b = a.find('Sai')
# c = a.find('Soi')
# d = a.find('kat')
# print(b)
# print(c)
# print(d)

# a =  "sai venkat"
# b = a.index('Soi') #Error(Value error)
# c = a.index('a')
# print(b)
# print(c)

# a =  "saivenkat123" #no spaces, no special character
# b = a.isalnum()
# print(b)

# a =  "sai_venkat"
# b = a.isalpha()
# print(b)

# a = "GITAᴔM"
# b = "sai venkat"
# c = a.isascii()
# d = b.isascii()
# print(c)
# print(d)

# print("\U0001f600")

# x = 'Sai_Venkat'
# y = 'Sai V'
# z = '12345'
# a = 'saiv28'
# print(x.isidentifier())  #isidentifier() alphanumeric ke True istadi alphanumeric lo space iste False istadi
# print(y.isidentifier())  #alphanumeric with _ iste True istadi
# print(z.isidentifier())
# print(a.isidentifier())   

# x = 'SAIVENKAT'
# y = 'saivenkat'
# print(x.islower()) # islower() True only if all in the strings are lower
# print(y.islower())  

# x = '123456789a'
# y = '12348885'
# z = '12346'
# a = y + z
# print(x.isnumeric()) # isnumeric() True only if all in the strings are numbers
# print(y.isnumeric())
# print(a.isnumeric())

# x = 'sjf.56'
# y = 'Hello\t '
# print(x.isprintable()) #isprintable() True only if all in the strings are characters
# print(y.isprintable())

# x = 'hello '
# y = ' '
# print(x.isspace())  #isspace() True only if all in the strings are spaces 
# print(y.isspace())  # eg : ' ' not ''

# x = 'Hello_1'
# y = 'Hello 123'
# print(x.istitle())   # The istitle() method returns True if all words in a text start with a upper case letter, AND the rest of the word are lower case letters, otherwise False.
# print(y.istitle())

# x = 'SAI'
# y = 'sai'
# print(x.isupper())    # isupper() if all in the string are uppercase
# print(y.isupper())

# x = 'sai'
# y = '45'
# print(x.join(y)) # join() ante two variables ni join chestadi kani chaala doubts vunnayi
# print(y.join(y))
# print(y.join(x))

# x = 'saiV'
# print(x.ljust(5, 'b'))
# print(x.ljust(9, 'p')) 

# x = 'SAIV'
# print(x.lower())

# x = ',,,,saiV'
# print(x.lstrip(',s'))

# x = 'SaiV'
# y = str.maketrans('S', 'k')
# z = x.translate(y)
# print(y)
# print(z)

# a = [101, 200, 22, 8, 8668]
# l = list(map(str, a))
# print(l)
# l1 = []
# for i in l:
# 	if i == i[::-1]:
# 		l1.append(i)
# print(l1)

# x = "ih This is python programming"
# print(x.partition("python")) #partition ante eh word aithe istavo aa word ni 3 strings ga marustadi
# print(x.partition("c"))
# print(x.partition("ih"))

# x = "ih This is python programming"
# print(x.replace("ih", "Hi"))  #replace ante two arguments ivali 
# print(x.replace("python", "c"))
# print(x.replace("pr", "oo"))


# x = "ih this is ih"
# print(x.rfind("ih")) #rfind ante oka substring lo vunna value ekkada vundo istadi
# print(x.rfind("is"))   #oka vela value malli repeat ayithe appudu last lo em vundo ade istadi
# print(x.find("i"))    
# print(x.find("Hi"))   #The rfind() method returns -1 if the value is not found

# x = "ih this is ih"
# print(x.rindex("ih")) #rindex, rfind rendu same eh
# print(x.rindex("is"))
# print(x.rindex("Hi"))  #Error istadi

# x = "ih"
# print(x.rjust(15, "p"))  #rjust two arguments (number, " ") number anedi > len of the given variable avvali
# print(x.rjust(10, "h"))
# print(x.rjust(4,"l"))

# x = "ih this is ih"
# print(x.rpartition("ih"))   #rpartition ante partition lane
# print(x.rpartition("is"))
# print(x.rpartition("Hi"))

# x = "mu, hi, ih, huuu" 
# print(x.rsplit(","))  #rsplit two arguments ("", number) enni numbers oke string lo kavali
# print(x.rsplit(",", 2))

# x = ",.........mu, hi, ih, huuu,....."
# print(x.rstrip(",.....")) #rstrip ante right side di tesestaadi
# print(x.lstrip(",."))  #lstrip ante left side di tesestadi

# x = "mu, hi, ih, huuu" 
# print(x.split(","))  
# print(x.split(",", 2))

# x = "hello\n"
# print(x.splitlines())

# txt = "Hi, welcome to my world."
# x = txt.startswith(("Hello", "Hi"))
# print(x)

# txt = ",,,,,rrttgg.....banana....rrr"
# x = txt.strip(",.grt")
# print(x)

# txt = "     banana     "
# x = txt.strip()
# print("of all fruits", x, "is my favorite")

# txt = "Hello My Name Is PETER"
# x = txt.swapcase()
# print(x)

# txt = "Welcome to my world"
# x = txt.title()
# print(x)

# mydict = {83:  80}
# txt = "Hello Sam!"
# print(txt.translate(mydict))

# txt = "Hello my friends"
# x = txt.upper()
# print(x)

# txt = "50"
# x = txt.zfill(10)
# print(x)

# a = "hello"
# b = "welcome to the jungle"
# c = "10.000"
# print(a.zfill(10))
# print(b.zfill(10))
# print(c.zfill(10))

# n = 153
# dc = 0
# t = n
# while (t != 0) :
# 	t = t // 10
# 	dc = dc + 1
# t = n
# ams = 0
# while (t != 0) :
      #       rem = t % 10
#       ams = ams + pow(rem, dc)	
#       t = t // 10
# if ams == n :
# 	print("Armstrong")
# else :
# 	print("Not Armstrong")

# n = 121
# rev = 0
# t = n
# while n != 0:
#     rem = n % 10
#     rev = rev * 10 + rem
#     n = n // 10
# if t == rev:
#     print("It is a palindrome")
# else:
#     print("It is not a palindrome")

# num = int(input("enter :"))
# temp = num 
# rev = 0
# while temp>0 :
# 		rem = tem % 10
# 		rev = (rev*10)+rem
# 		temp = temp//10
# if num == rev : 
# 	print("pal")
# else :
# 	print("not pal")



#armstrong:::::
# n=371
# i=0
# t=n
# while(n!=0):
# 	n=n//10
# 	i=i+1
# n=t
# ams=0
# while(n!=0):
# 	rem=n%10
# 	ams= ams+pow(rem,i)
# 	n//=10
# if(ams==t):
# 	print("yes")
# else:
# 	print("no")



#palindrome:::
# n = 282
# rev = 0
# t = n
# while n != 0:
#     rem = n % 10
#     rev = rev * 10 + rem
#     n = n // 10
# if t == rev:
#     print("It is a palindrome")
# else:
#     print("It is not a palindrome")



#prime:::

# import math
# n = 4
# i = 2
# while (i <= int(math.sqrt(n))):
# 	if n % i == 0:
# 		print("Not a prime")
# 		break
# 	i = i + 1
# else :
# 	print("Prime")

# import math
# n = 5
# i = 2
# while (i <= int(math.sqrt(n))):
# 	if n % i == 0:
# 		print("Not a prime")
# 		break
# 	i = i + 1
# else :
					

# import math
# x = 10
# y = 20
# for n in range(x, y + 1):
#     i = 2
#     while (i <= int(math.sqrt(n))):
#         if n % i == 0:
#             break 
#         i += 1
#     else:
#         print(n," is a Prime")

# import math
# x = 10
# y = 20
# n = x
# while n <= y:
#     i = 2
#     while i <= int(math.sqrt(n)):
#         if n % i == 0:
#             break
#         i += 1
#     else:
#         print(n, "is a Prime")
#     n += 1    
 
# Prime number or not

# import math
# n = 5
# i = 2
# while (i <= int(math.sqrt(n))):
# 	if n % i == 0:
# 		print("Not a prime")
# 		break
# 	i = i + 1
# else :
# 	print("Prime")


# Prime numbers between two numbers
# import math
# x = 10
# y = 20
# for n in range(x, y + 1):
#     i = 2
#     while (i <= int(math.sqrt(n))):
#         if n % i == 0:
#             break 
#         i += 1
#     else:
        
#         print(n," is a Prime")

# import math
# x = 10
# y = 20
# n = x
# while n <= y:
#     i = 2
#     while i <= int(math.sqrt(n)):
#         if n % i == 0:
#             break
#         i += 1
#     else:
#         print(n, "is a Prime")
#     n += 1

# Palindrome between two numbers

# x = 0
# y = 100
# n = x

# while n <= y:
#     t = n 
#     rev = 0  
#     while t != 0:  
#         rem = t % 10
#         rev = rev * 10 + rem
#         t = t // 10
#     if n == rev:
#         print(n, "is a palindrome")
#     n += 1


# Armstrong number

# x = 0
# y = 500
# n = x
# while n <= y:
#     i = 0
#     t = n
    #     while t != 0:
#         t = t // 10
#         i += 1
#     t = n
#     ams = 0
#     while t != 0:
#         rem = t % 10
#         ams += pow(rem, i)
#         t //= 10
    #     if ams == n:
#         print(n, "is an Armstrong number")
    #     n += 1

# # program to find sum of first n terms in infite series 1 + x/1! + x^2/2! + x^3/3! + ....... ???
# n = int(input("Enter n value"))
# x = float(input())
# # n = 3
# # x = 2
# sum = 1
# if(n ==1):
# 	print(sum)
# else :
# 	i = 1
# 	while (n > 1):
# 		f = 1
# 		t = i
# 		while(i > 1):
# 			f = f * i
# 			i = i -1
# 		i = t
# 		sum = sum + pow(x, i) / f
# 		i = i + 1
# 		n = n - 1
# 	print(sum)

# # Program to find sum of first n terms in infinite series 1 - x / 1! + x^2 / 2! -......... 
# n = 4 #n is number of terms
# x = 3 # x is the number exponent
# sum = 1
# if(n ==1):
# 	print(sum)
# else :
# 	i = 1
# 	sign = -1
# 	while (n > 1):
# 		f = 1
# 		t = i
# 		while(i > 1):
# 			f = f * i
# 			i = i -1
# 		i = t
# 		sum = sum + (sign*(pow(x, i)) / f)
# 		i = i + 1
# 		n = n - 1
# 		sign = sign * -1
# 	print(sum)

# # Program to find sum of first n terms in infinite series 1 - x ^ 2/ 2! + x^4 / 4! -......... 
# n = 4 #n is number of terms
# x = 3 # x is the number exponent
# sum = 1
# if(n ==1):
# 	print(sum)
# else :
# 	i = 1
# 	sign = -1
# 	while (n > 1):
# 		f = 1
# 		t = i
# 		while(i > 1):
# 			f = f * i
# 			i = i -1
# 		i = t
# 		sum = sum + (sign*(pow(x, i)) / f)
# 		i = i + 2
# 		n = n - 1
# 		sign = sign * -1
# 	print(sum)

# #Program to find 1 - (x/sigma1) + (x^2/sigma2) - (x^3/sigma3) + .........
# n = int(input("Enter the number of terms: "))
# x = float(input("Enter the value of x: "))
# sum = 1
# if n == 0:
#     print("Zero terms.")
# elif n < 0:
#     pass
# elif n == 1:
#     print("Sum of terms is:", sum)
# else:
#     i = 1
#     sign = -1
#     while n > 1:
#         # Calculate sigma (sum of first 'i' natural numbers)
#         sigma = (i * (i + 1)) // 2
#         # Update the sum with the current term
#         sum = sum + (sign * (pow(x, i) / sigma))
#         # Prepare for the next term
#         i += 1
#         n -= 1
#         sign *= -1
#     print("Sum of terms is:", sum)

#check whetther the number is prime or not
# n = int(input(""))
# for i in range(2,n) :
#  if n%i==0 :
#  	print("not pr")
#  	break
#  else :
#    print("pr")
#    break

# i = 5
# while (i > 0):
#     print(i)
#     if (i == 2):
#         break
#     i = i - 1
# else:
#     print("condition beside while is false")

# i = 2
# while (i):
#     print(i)
#     if (i == 2):
#         break
#     i = i - 1
# else:
#     print("condition beside while is false")

# i = 2
# while (i):
#     print(i)
#     # if (i == 2):
#         #break
#     i = i - 1
# else:
#     print("condition beside while is false")

# s = "VENU GANGADHAR"
# i = 0
# while (i < len(s)):
#     print(s[i])
#     i = i + 1
# else:
#     print("Array exausted")

# s = "MALAYALAM IS A PALINDROME"
# words = s.split() 
# i = 0
# while i < len(words):
#     word = words[i]
#     if word == word[::-1]:
#         print(word)
#     i += 1
# else:
#     print("Checked all words")

# s = "23 VENU 17 GANGADHAR 19 20 30 5"
# words = s.split()

# for word in words:
#     if word.isdigit():
#         number = int(word)
#         if number > 1 and all(number % i != 0 for i in range(2, int(number**0.5) + 1)):
#             print(number)

#27/01/2025

# for i in "GITAM":
#     pass
# else:
#     print(i)

# for i in "GITAM":
#     if (i == "T"):
#         break
#     print(i)
# else:
#     print(i)

# for i in "GITAM":
#     if (i == "T"):
#         continue
#     print(i)
# else:
#     print(i)

# for i in range(1,10):
#     print(i)
# else:
#     print(i)

# for i in range(1,10):
#     if (i == 5):
#         break
#     print(i)
# else:
#     print(i)

# for i in range(1,10):
#     if (i == 5):
#         continue
#     print(i)
# else:
#     print(i)

# c = 0
# s = ["a", 'b', 'e', '''d''', 'f', "i"]
# for i in s:
#     if i in ['a', 'e', 'i', 'o', 'u']:
#         c += 1
# else:
#     print("Numebr of vowels:", c)

# c = 0
# s = ["a", 'b', 'e', '''d''', 'f', "i"]
# for i in s:
#     if i in ['a', 'e', 'i', 'o', 'u']:
#         break
# else:
#     print("Numebr of vowels:", c)

# c = 0
# s = ["a", 'b', 'e', '''d''', 'f', "i"]
# for i in s:
#     if i not in ['a', 'e', 'i', 'o', 'u']:
#         c += 1
# else:
#     print("Numebr of Consonents:", c)

# c = 0
# s = "gitam"
# for i in s:
#     if i not in ['a', 'e', 'i', 'o', 'u']:
#         c += 1
# else:
#     print("Numebr of Consonents:", c)

# c = 0
# s = "gitam"
# for i in s:
#     if i in ['a', 'e', 'i', 'o', 'u']:
#         c += 1
# else:
#     print("Numebr of Vowels:", c)

# n = 4#int(input("Enter number of rows:"))
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print(j, end="")
#     print()

# n = 4#int(input("Enter number of rows:"))
# for i in range(1, n+1):
#     for j in range(i,0,-1):
#         print(j, end="")
#     print()

# n = 4#int(input("Enter number of rows:"))
# s = 30
# for i in range(1, n+1):
#     for k in range(1 , s+1):
#         print(" ", end="")
#     for j in range(i,0,-1):
#         print(j, end=" ")
#     s = s -3
#     print()

# n = 4#int(input("Enter number of rows:"))
# s = 30
# for i in range(1, n+1):
#     for k in range(1 , s+1):
#         print(" ", end="")
#     for j in range(i,0,-1):
#         print("*", end=" ")
#     s = s -3
#     print()

# n = 5#int(input("Enter number of rows:"))
# s = 30# s = space
# for i in range(1, n+1):
#     for k in range(1 , s+1):
#         print(" ", end="")
#     for j in range(i,0,-1):
#         print(j, end="  ")
#     for j in range(j+1, i+1):
#         print(j,end="  ")
#     s = s - 3
#     print()

# n = 5#int(input("Enter number of rows:"))
# s = 30
# for i in range(1, n+1):
#     for k in range(1 , s+1):
#         print(" ", end="")
#     for j in range(i,0,-1):
#         print(j, end="  ")
#     for j in range(j+1, i+1):
#         print(j,end="  ")
#     s = s - 3
#     print()
# s = s+6
# for i in range(n-1,0,-1):
#     for k in range(1,s+1):
#         print(" ",end="")
#     for j in range(i,0,-1):
#         print(j, end="  ")
#     for j in range(j+1, i+1):
#         print(j,end="  ")
#     s = s + 3
#     print()

# n = 5  
# s = 30
# for i in range(1, n + 1):
#     for k in range(1, s + 1):
#         print(" ", end="")
#     for j in range(1, i + 1):
#         print(i, end="     ")
#     s -= 3
#     print()
# s += 6
# for i in range(n - 1, 0, -1):
#     for k in range(1, s + 1):
#         print(" ", end="")
#     for j in range(1, i + 1):
#         print(i, end="     ")
#     s += 3
#     print()

# 29-1-25

# l =[1,2,3,45]
# l.append(10)# add an element at the end of the list
# print(l)

# l = [1,2,3]
# l.clear()# remove all elements from the list
# print(l)

# l = ["venkat",1,2,3.456]
# v=l.copy() # returns a copy of the list, to return a copy we should keep it in another variable
# print(v)

# l=[6,7,5,6,8,7,5,6,7]# count() returns the no. of elements with  the specific value
# print(l.count(6))

# l=[10,20,30]
# l1=[40,50,60,70,80]
# l.extend(l1)# add the elements of the list to the current list .
# print(l)

# l=[2,3,4]
# l1={'a':"apple",'b':"ball"}
# l.extend(l1.keys())
# print(l)
# l.extend(l1.values())
# print(l)

# l=[3,5,7,5]# index returns the position of specific values at its first repetation
# print(l.index(5))

# l=[2,4,3,6,3,5,7,2]
# l.insert(6,9)# add the number at the speciufic position 
# print(l)

# l=[2,4,3,6,3,5,7,2]
# l.pop(3)# pop removes the at the specific position
# print(l)
# print(l.pop(3))

# l=[2,4,3,6,3,5,7,2]
# l.remove(4)# remove removes the position of specific values at its first repetation
# print(l)

# l=[2,4,3,6,3,5,7,2]
# l.reverse()# returns the list with rewriting it in reverse order
# print(l)

# l=[2,4,3,6,3,5,7,2]
# l.sort()# make the no. in the list in the asscending order
# print(l)

# l=[]
# m=3# int(input("enter no. of rows:"))
# n=3# int(input("enter no. of columns:"))
# for i in range(1,m+1):
#     l1=[]
#     print("enter",n,"elements to rows",i)
#     for j in range(1,n+1):
#         l1.append(int(input()))
#     l.append(l1)
# print("the resulting matrix is :")
# for i in range(0,m):
#     for j in range(0, n):
#         print(l[i][j],end=" ")
#     print()

# # Tuples are used to store multiple items in a single variable.
# # Tuple is one of 4 built-in data types in Python used to store collections of data,
# # the other 3 are List, Set, and Dictionary, all with different qualities and usage.
# # A tuple is a collection which is ordered and unchangeable.
# # Tuples are written with round brackets.
# # Tuple items are ordered, unchangeable, and allow duplicate values.
# # Tuple items are indexed, the first item has index [0], the second item has index [1] etc.

# thistuple = ("apple", "banana", "cherry", "apple", "cherry")
# print(thistuple)

# thistuple = ("apple", "banana", "cherry")
# print(len(thistuple))

# thistuple = ("apple",)
# print(type(thistuple))

# thistuple = ("apple")
# print(type(thistuple)) #not a tuple

# tuple1 = ("apple", "banana", "cherry")
# tuple2 = (1, 5, 7, 9, 3)
# tuple3 = (True, False, False) #Tuple items can be of any data type:

# tuple1 = ("abc", 34, True, 40, "male") #A tuple can contain different data types:

# thistuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
# print(thistuple)   #It is also possible to use the tuple() constructor to make a tuple.

# Access Tuple Items
# You can access tuple items by referring to the index number, inside square brackets:

# thistuple = ("apple", "banana", "cherry")
# print(thistuple[1])

# thistuple = ("apple", "banana", "cherry")
# print(thistuple[-1]) #-1 refers to the last item, -2 refers to the second last item etc.

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[2:5]) #You can specify a range of indexes by specifying where to start and where to end the range.

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[:4]) #By leaving out the start value, the range will start at the first item:

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[2:]) #By leaving out the end value, the range will go on to the end of the tuple:

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[-4:-1])

# thistuple = ("apple", "banana", "cherry")
# if "apple" in thistuple:
#   print("Yes, 'apple' is in the fruits tuple")

# Python - Update Tuples

# Convert the tuple into a list to be able to change it:

# x = ("apple", "banana", "cherry")
# y = list(x)
# y[1] = "kiwi"
# x = tuple(y)
# print(x)

# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.append("orange")
# thistuple = tuple(y)
# print(y)

# thistuple = ("apple", "banana", "cherry")
# y = ("orange",)
# thistuple += y

# print(thistuple)

# Remove Items

# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.remove("apple")
# thistuple = tuple(y)
# print(y)

# thistuple = ("apple", "banana", "cherry")
# del thistuple
# print(thistuple) #this will raise an error because the tuple no longer exists

# Python - Unpack Tuples

# fruits = ("apple", "banana", "cherry")
# (green, yellow, red) = fruits
# print(green)
# print(yellow)
# print(red)

# fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
# (green, yellow, *red) = fruits
# print(green)
# print(yellow)
# print(red)   
# If the number of variables is less than the number of values, 
# you can add an * to the variable name and the values will be assigned to the variable as a list:

# fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
# (green, *tropic, red) = fruits
# print(green)
# print(tropic)
# print(red)
#If the asterisk is added to another variable name than the last, 
#Python will assign values to the variable until the number of values left matches the number of variables left.

#Python - Loop Tuples

# thistuple = ("apple", "banana", "cherry")
# for x in thistuple:
#   print(x)

# thistuple = ("apple", "banana", "cherry")
# for i in range(len(thistuple)):
#   print(thistuple[i])

# thistuple = ("apple", "banana", "cherry")
# i = 0
# while i < len(thistuple):
#   print(thistuple[i])
#   i = i + 1

# Python - Join Tuples

# tuple1 = ("a", "b" , "c")
# tuple2 = (1, 2, 3)
# tuple3 = tuple1 + tuple2
# print(tuple3)

#Multiply Tuples

# fruits = ("apple", "banana", "cherry")
# mytuple = fruits * 2
# print(mytuple)

# Python Tuple count() Method

# thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
# x = thistuple.count(5)
# print(x)

# thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
# x = thistuple.index(8)
# print(x) 

# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print(thisdict)
# print(thisdict["brand"])
#Ordered or Unordered?
#As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.
#Dictionaries are changeable, meaning that we can change, 
#add or remove items after the dictionary has been created.

# #Dictionaries cannot have two items with the same key:
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964,
#   "year": 2020
# }
# print(thisdict)

# A function is a block of code which only runs when it is called.
# You can pass data, known as parameters, into a function.
# A function can return data as a result.

# Creating a Function
# In Python a function is defined using the def keyword:

# def my_function():
#   print("Hello from a function")


# Calling a Function
# To call a function, use the function name followed by parenthesis:

# def my_function():
#   print("Hello from a function")
# my_function()


# def add(x,y):
#   return x+y
# x=10
# y=20
# print(add(x,y))



# def my_function(fname):
#   print(fname + " Refsnes")
# my_function("Emil") #Emil Refsnes
# my_function("Tobias")#Tobias Refsnes
# my_function("Linus")#Linus Refsnes

# def add(a,b):
#   a+=1
#   b+=1
#   print("a=",a,"b=",b)
#   return a+b
# x=10
# y=20
# print(add(x,y))
# print("x=",x,"y=",y)

# def add():
#   a=10
#   b=30
#   return a+b
# print(add())


# def my_function(fname, lname):
#   print(fname + " " + lname)
# my_function("Emil", "Refsnes")

# def add():
#   x=10#user input can be given
#   y=20#user input can be given
#   print(x+y)
# add()

# def add(l):
#   print(type(l),l)
#   sum=0
#   for i in l.values():
#       sum+=i
#   print(sum)
# s=eval(input())
# add(s)

# def add(cgpa, Gender, name, roll, university):
#     print("University:", university)
#     print("Name of the Student:", name)
#     print("Gender:", Gender)
#     print("Roll Number:", roll)
#     print("CGPA of the Student:",cgpa
# add(roll = 1,university = "gitam",cgpa = 9.5,name ="Venu",Gender ="M")

# def add(**a):
#     print(type(a))
#     print("NAME:",a['name'])
# add(roll = 1,university = "gitam",cgpa = 9.5,name ="Venu",Gender ="M")

# def add(x,y):
#     return x+y
#     x=+1
#     y=+1
#     print("x=",x,"y=",y)
#     return x+y
# x=5
# # int(input("Enter 1st number"))
# y=6
# # int(input("Enter 2nd number"))
# print("sum of",x,"and",y,"is",add(x,y))
# print("x=",x,"y=",y)

# # Tuples are used to store multiple items in a single variable.
# # Tuple is one of 4 built-in data types in Python used to store collections of data,
# # the other 3 are List, Set, and Dictionary, all with different qualities and usage.
# # A tuple is a collection which is ordered and unchangeable.
# # Tuples are written with round brackets.
# # Tuple items are ordered, unchangeable, and allow duplicate values.
# # Tuple items are indexed, the first item has index [0], the second item has index [1] etc.

# thistuple = ("apple", "banana", "cherry", "apple", "cherry")
# print(thistuple)

# thistuple = ("apple", "banana", "cherry")
# print(len(thistuple))

# thistuple = ("apple",)
# print(type(thistuple))

# thistuple = ("apple")
# print(type(thistuple)) #not a tuple

# tuple1 = ("apple", "banana", "cherry")
# tuple2 = (1, 5, 7, 9, 3)
# tuple3 = (True, False, False) #Tuple items can be of any data type:

# tuple1 = ("abc", 34, True, 40, "male") #A tuple can contain different data types:

# thistuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
# print(thistuple)   #It is also possible to use the tuple() constructor to make a tuple.

# Access Tuple Items
# You can access tuple items by referring to the index number, inside square brackets:

# thistuple = ("apple", "banana", "cherry")
# print(thistuple[1])

# thistuple = ("apple", "banana", "cherry")
# print(thistuple[-1]) #-1 refers to the last item, -2 refers to the second last item etc.

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[2:5]) #You can specify a range of indexes by specifying where to start and where to end the range.

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[:4]) #By leaving out the start value, the range will start at the first item:

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[2:]) #By leaving out the end value, the range will go on to the end of the tuple:

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[-4:-1])

# thistuple = ("apple", "banana", "cherry")
# if "apple" in thistuple:
#   print("Yes, 'apple' is in the fruits tuple")

# Python - Update Tuples

# Convert the tuple into a list to be able to change it:

# x = ("apple", "banana", "cherry")
# y = list(x)
# y[1] = "kiwi"
# x = tuple(y)
# print(x)

# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.append("orange")
# thistuple = tuple(y)
# print(y)

# thistuple = ("apple", "banana", "cherry")
# y = ("orange",)
# thistuple += y

# print(thistuple)

# Remove Items

# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.remove("apple")
# thistuple = tuple(y)
# print(y)

# thistuple = ("apple", "banana", "cherry")
# del thistuple
# print(thistuple) #this will raise an error because the tuple no longer exists

# Python - Unpack Tuples

# fruits = ("apple", "banana", "cherry")
# (green, yellow, red) = fruits
# print(green)
# print(yellow)
# print(red)

# fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
# (green, yellow, *red) = fruits
# print(green)
# print(yellow)
# print(red)   
# If the number of variables is less than the number of values, 
# you can add an * to the variable name and the values will be assigned to the variable as a list:

# fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
# (green, *tropic, red) = fruits
# print(green)
# print(tropic)
# print(red)
#If the asterisk is added to another variable name than the last, 
#Python will assign values to the variable until the number of values left matches the number of variables left.

#Python - Loop Tuples

# thistuple = ("apple", "banana", "cherry")
# for x in thistuple:
#   print(x)

# thistuple = ("apple", "banana", "cherry")
# for i in range(len(thistuple)):
#   print(thistuple[i])

# thistuple = ("apple", "banana", "cherry")
# i = 0
# while i < len(thistuple):
#   print(thistuple[i])
#   i = i + 1

# Python - Join Tuples

# tuple1 = ("a", "b" , "c")
# tuple2 = (1, 2, 3)
# tuple3 = tuple1 + tuple2
# print(tuple3)

#Multiply Tuples

# fruits = ("apple", "banana", "cherry")
# mytuple = fruits * 2
# print(mytuple)

# Python Tuple count() Method

# thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
# x = thistuple.count(5)
# print(x)

# thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
# x = thistuple.index(8)
# print(x)

# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print(thisdict)
# print(thisdict["brand"])
#Ordered or Unordered?
#As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.
#Dictionaries are changeable, meaning that we can change, 
#add or remove items after the dictionary has been created.

#Dictionaries cannot have two items with the same key:
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964,
#   "year": 2020
# }
# print(thisdict)

# d={1:10,2:20,3:30}
# d1=d.copy()
# print(d1)
# d.clear()
# print(d)

# l={1,2,3,4}
# d=dict.fromkeys(l,10)
# print(d)

# l="gitam"
# d=dict.fromkeys(l,10)
# print(d)


# l="gitam"
# d=dict.fromkeys(l,10)
# print(d)
# l=l+"hai"
# print(l)
# print(d)

# l="gitam"
# l1={10,20,30}
# d=dict.fromkeys(l,l1)
# print(d)
# l1.add(40)
# print(l1)
# print(d)

# d={"a":"apple","b":"ball","c":"cat"}
# print(d.get("a"))

# d={"a":"apple","b":"ball","c":"cat"}
# d={1:10,2:20,3:30}
# i=d.items()
# print(i)
# d['e']='elephant'
# print(d)
# print(i)

# d={"a":"apple","b":"ball","c":"cat"}
# i=d.keys()
# print(i)
# d['d']='dog'
# print(i)
# print(d)

# d={"a":"apple","b":"ball","c":"cat"}
# print(d.pop('c','none'))
# print(d)

# car = {"brand": "Ford","model": "Mustang","year": 1964}
# car.popitem()
# print(car)

# car = {"brand": "Ford","model": "Mustang","year": 1964}
# x = car.setdefault("model", "Bronco")
# print(x)

# car = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }

# car.update({"color": "White"})

# print(car)

# import sys
# x = 5
# y = 10
# if x == 5 and y == 10:
#     sys.exit("Exiting program")
# print("This will not be printed")

# A function is a block of code which only runs when it is called.
# You can pass data, known as parameters, into a function.
# A function can return data as a result.

# Creating a Function
# In Python a function is defined using the def keyword:

# def my_function():
#   print("Hello from a function")


# Calling a Function
# To call a function, use the function name followed by parenthesis:

# def my_function():
#   print("Hello from a function")
# my_function()


# def add(x,y):
#   return x+y
# x=10
# y=20
# print(add(x,y))



# def my_function(fname):
#   print(fname + " Refsnes")
# my_function("Emil") #Emil Refsnes
# my_function("Tobias")#Tobias Refsnes
# my_function("Linus")#Linus Refsnes

# def add(a,b):
#   a+=1
#   b+=1
#   print("a=",a,"b=",b)
#   return a+b
# x=10
# y=20
# print(add(x,y))
# print("x=",x,"y=",y)

# def add():
#   a=10
#   b=30
#   return a+b
# print(add())


# def my_function(fname, lname):
#   print(fname + " " + lname)
# my_function("Emil", "Refsnes")

# def add():
#   x=10#user input can be given
#   y=20#user input can be given
#   print(x+y)
# add()

# def add(l):
#   print(type(l),l)
#   sum=0
#   for i in l.values():
#       sum+=i
#   print(sum)
# s=eval(input())
# add(s)

# def add(cgpa, Gender, name, roll, university):
#     print("University:", university)
#     print("Name of the Student:", name)
#     print("Gender:", Gender)
#     print("Roll Number:", roll)
#     print("CGPA of the Student:",cgpa
# add(roll = 1,university = "gitam",cgpa = 9.5,name ="Venu",Gender ="M")

# def add(**a):
#     print(type(a))
#     print("NAME:",a['name'])
# add(roll = 1,university = "gitam",cgpa = 9.5,name ="Venu",Gender ="M")

 