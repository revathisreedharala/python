"""
# Typecasting --> Converting one type to another type



# float -> int
#        -> complex
#        -> bool

# bool -> int
#       -> float
#       -> complex

# complex -> int
#          -> float
#          -> bool
"""

# Float typecasting
price = 12.8

a = int(price)
print(a)
print(type(a))

b = complex(price)
print(b)
print(type(b))

c = bool(price)
print(c)
print(type(c))


# Boolean typecasting
status = False

a = int(status)
print(a)
print(type(a))

b = float(status)
print(b)
print(type(b))

c = complex(status)
print(c)
print(type(c))


# Complex typecasting
number = 7 + 4j

a = int(number.real)
print(a)
print(type(a))

b = float(number.real)
print(b)
print(type(b))

c = bool(number)
print(c)
print(type(c))
