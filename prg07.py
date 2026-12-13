mydict = {"Name": "Nandakishore",
          "Surname": "Basu",
          "Class": "X-C"}

print(mydict)

mydict["Roll"] = 18 #adding entry
mydict["Project Language"] = "Python" #adding entry

for key in mydict:
  print(f"{key} : {mydict[key]}")