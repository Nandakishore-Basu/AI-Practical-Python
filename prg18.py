#Taking into consideration the standard rule
#Numbers 1-3999 only are expressable in roman numeral
def convert(n: int):
  if n>0 and n<4000:
    specificValues = [(1, "I"), (4,"IV"), (5, "V"),(9,"IX"), (10, "X"), (40, "XL"), (50, "L"), (90, "XC"), (100, "C"), (400, "CD"), (500, "D"), (900, "CM"), (1000, "M")]
    romanNumeral = ""
    i = len(specificValues) - 1
    while n!=0:
      if specificValues[i][0] <= n:
        romanNumeral += specificValues[i][1]
        n -= specificValues[i][0]
      else:
        i -= 1
    return romanNumeral
  else: 
    return "Not Possible for Numbers lesser than 1 or greater than 3999"

print(convert(91))
print(convert(2857))
print(convert(3999))
print(convert(4000))
print(convert(0))