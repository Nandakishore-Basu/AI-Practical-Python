textfileName1 = input("File 1: ")
textfileName2 = input("File 2: ")

t1 = open(textfileName1)
t2 = open(textfileName2, "w")
t2.write(t1.read())
t1.close()
t2.close()