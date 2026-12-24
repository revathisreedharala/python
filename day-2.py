"""
Tokens--> tokens are the building blocks for a script..
keywords,literals,identifiers,punctuators,variables,operators..,

keywords---->keywords are the reserved words in python
There are 35 keywords in python,which have their own meaning...
if, else,for,while,true,false,none,etc...
all keywords are lowercase except true,false,none..

variables--->Its is a placeholder. it is a namedmemory loction...
which holds the value...
we can even use underscore as a variable,we can start with uppercase,lowercase
but we cannot start with a number, we also cannot have spaces in between
name="revathi"
place="vizag"
batch="PFS-VSP-010"
age=22
print(name)
print(age)
print(place)
print(batch)
#print(bash)#it raises syntax error as we didnot close the brace
#print(Batch)#NameError as we have given caps-->python in case-sensitive##
#1batch='pfs'#you cannot use symbols
#^batch='pfs'
email_id = 'revathisreedharala15.com'#we use underscores to combine multiple variable
print(email_id)
_=17#underscore as a temp varibles
print(_)
#True=45#cannot use keywords as variables names
#print(True)

#multiassignment of variables
a=10
a,b='a','codegnan'
print(a)
print(b)
#a,b=10,4'poll'#valueError
#print(a)
#a,b=b,a;print(a)
#print(b)#swapping
a,b,c,d=9,4.5,'codegnan',True
print(d)
a,b,c,d=9,4.5,'codegnan',true#raises nameError
print(d)

#Identifiers-->names given to varibles,functions,classes,modules....
#They also follow the rules of variables...


#literals, punctuators,operators..

#literals-->these are the constants assigned to a variables
name = "codegnan"
age = 9
price = 17.15
validation = True
print(price)
print(type(price))#returns the datatype of an object
print(type(validation))

#punctuators-->They helps us in storing data-->[],(),{}
#[]--->lists ,()-->Tuples ,{}-->dictionaries and sets

#Operators-->opertors perform opertions over operands
# +, -, *, /, **,% (modulus), //

price = 1250
discount = 0.10
tax = 0.05
final_bill =price*(1-discount)+(price*(1-discount))*tax
print(final_bill)

#datatypes-->Built-in datatypes -->Numeric datatypes,Boolean datatype
#None type,sequences (collections)-->strings,lists,tuples,sets,dictionaries
#(Mapping)
#python by default allows type (Implicit)

#Numeric --> int,float,complex
#integer-->
age = 32
print(age)
print(type(age))

#float-->discount,prices,temp,pressure,humidity..
discount = 0.5
temperature = 33.5
pressure = 1.56
rainfall = 12.5
print(rainfall)
print(type(rainfall))

i4 = 23
data = 2+i4
print(data)
#complex-->real and imaginary
#so i is not needed we use j
data =2+3j
print(data)
print(type(data)

#Boolean -->validations True/False
valid = True
print(valid)
print(type(valid))
"""

#Typecasting-->converting one type to another type
#int-->float,complex,bool
#Every built-in datatype is a bulit-in function...
age=9
b=float(age)
print(b)
print(type(b))
c=float()
print(c)
d=complex(age) #converting to complex type...
print(d)
e = bool(age)#bool(anything)-->True,bool(nothing)-->False
print(e)
print(type(e))










