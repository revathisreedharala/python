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
"""

#Identifiers-->names given to varibles,functions,classes,modules....
#They also follow the rules of variables...
a,b,c="codegnan",9,45
print(a)


