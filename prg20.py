str1 = "Hello World, this string is to be reversed."
words = str1.split(" ")
wordsReversed = []
for i in range(len(words)-1,-1,-1):
  wordsReversed.append(words[i])
str1Reversed = ""
for word in wordsReversed:
  str1Reversed+=word+" "
print(str1Reversed)