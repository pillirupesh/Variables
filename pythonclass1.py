Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
print(7+9)
16
a=10
print(a)
10
b=30
print(b)
30
x=100
print(x)
100
x=100
print(X)
SyntaxError: multiple statements found while compiling a single statement
5=10
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
7=100
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
a7=100
print(a7)
100
7a=40
SyntaxError: invalid decimal literal
a0123456789=30
print(a0123456789)
30
name="Happy New Year"
print(name)
Happy New Year
print("name")
name
place="vij"
print(place)
vij
country="india"
print(country)
india
#special character
#=100
@=12
SyntaxError: invalid syntax
_=100
print(_)
100
_a=100
print(_a)
100
#keywords
if=20
SyntaxError: invalid syntax
else=100
SyntaxError: invalid syntax
#single line multiple values
a=3,b=2
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=3;b=2
print(a,b,a+b)
3 2 5
a,b=2,3
print(a,b)
2 3
#multiple values unpacking
a=b=c=20
print(a,b,c)
20 20 20
a,b,c=1,2,3,4,5,6,
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    a,b,c=1,2,3,4,5,6,
ValueError: too many values to unpack (expected 3, got 6)
>>> a,b,c=1,2,3
>>> print(a,b,c)
1 2 3
>>> #dont give spaces
>>> first name= rupesh
SyntaxError: invalid syntax
>>> #u must give underscore
>>> first_name=Rupesh
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    first_name=Rupesh
NameError: name 'Rupesh' is not defined
>>> first_name="Happy new year"
>>> print(first_name)
Happy new year
>>> first name="happy new year"
SyntaxError: invalid syntax
>>> # adding variables
>>> Fname="Happy New"
>>> lname="year"
>>> print(Fname+Lname)
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    print(Fname+Lname)
NameError: name 'Lname' is not defined. Did you mean: 'lname'?
>>> print(Fname+lname)
Happy Newyear
>>> a="rupe"
>>> b="sh"
>>> print(a+" "+b)
rupe sh
>>> #unpacking and delet keyword
>>> a,b,c=(1,2,3)
>>> print(a,b,c)
1 2 3
>>> a=100
>>> print(a)
100
>>> #casesensitive
>>> Age=10
>>> print(Age)
10
>>> AGE=20
>>> print(AGE)
20
