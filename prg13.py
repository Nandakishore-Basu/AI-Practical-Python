s1 = int(input("Side 1 = "))
s2 = int(input("Side 2 = "))
s3 = int(input("Side 3 = "))

hyp = max(s1, s2, s3)
hypSquare = hyp**2
sumSquare = s1**2 + s2**2 + s3**2 - hypSquare

print("Right Angled Triangle" if hypSquare == sumSquare else "NOT Right Angled Triangle")