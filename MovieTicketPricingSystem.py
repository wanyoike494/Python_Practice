# -*- coding: utf-8 -*-
"""
Created on Tue Dec 23 13:53:48 2025

@author: DELL
"""

ticket_price = 12
age = int(input("Input age: "))
student = input("are you a student y or n: ")
weekend = input("is it weekend t or f: ")

discount_age = 0
discount_student =  0


if age <= 12:
    discount_age += ticket_price*0.5
elif age  >= 60:
    discount_age += ticket_price*0.3
    
if student == 'y':
    discount_student += ticket_price*0.2
    print("Student")
    
if weekend == 't':
    ticket_price += 3
    print("Weekend")

ticket_price_payable =  ticket_price+discount_age+discount_student
  
print("age is equal to ", age)  
print("ticket price", ticket_price)
print("discount age", discount_age)
print("discount student", discount_student)
print("total payable is", ticket_price_payable)