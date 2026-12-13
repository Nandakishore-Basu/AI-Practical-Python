def performOpt(a, b):
  if b!=0: #providing all operations
    print(f"a = {a}, b = {b}\na + b = {a+b}\na - b = {a-b}\na / b = {a/b}\na * b = {a*b}\na // b = {a//b}\na % b = {a%b}\na ** b = {a**b}\n")  #\n => next line
  else: #remove the division part
    print(f"a = {a}, b = {b}\na + b = {a+b}\na - b = {a-b}\na * b = {a*b}\na ** b = {a**b}\n")

performOpt(2,4)
performOpt(4,2)
performOpt(3,0)
performOpt(0,0)