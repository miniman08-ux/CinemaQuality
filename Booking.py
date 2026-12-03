%%writefile cinema_booking.py
import math
import random
def cf(x):
return x*5
def af(x):
return x*15
def sf(x):
return x*10
def total(a,b,c):
return cf(a)+af(b)+sf(c)
def disc(t):
if t>=50:
return t*0.10
return 0
def final(t):
return t-disc(t)
t=total(2,3,1)
print("Subtotal:",t)
print("Discount:",disc(t))
print("Final fare:",final(t))
