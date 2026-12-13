def isPrime(a:int):
  if a == 0 or a == 1:
    return False
  if a>2:
    for i in range(2, a):
      if a%i == 0:
        return False
  return True

print(isPrime(1))
print(isPrime(2))
print(isPrime(3))
print(isPrime(4))
print(isPrime(10))