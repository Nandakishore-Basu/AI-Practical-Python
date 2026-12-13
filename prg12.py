def factorial(n:int):
  if n == 1 or n == 0:
    return 1
  return n*factorial(n-1)

for num in [0,1,2,5,10]:
  print(factorial(num))