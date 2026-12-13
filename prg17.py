#input: prg17Text.txt
with open("prg17Text.txt") as f:
  content = f.read().casefold()
  content = content.replace("\n", " ")
  wordlistRaw = content.split(" ")
  uniqueWordsetOrdered = sorted(set(wordlistRaw))

  for word in uniqueWordsetOrdered:
    print(word)