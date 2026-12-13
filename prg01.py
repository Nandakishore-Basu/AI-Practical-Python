def showDataType(var):
  return type(var)

'''
Numeric Data Types in Python: 
Integer (int), 
Float (float - with decimal points), 
Complex (complex - real + imaginary part)
'''

for item in [1, 1.5, 1 + 5j ]: 
  print(f"{item}: {showDataType(item)}")