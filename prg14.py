def fibTermNth(n:int):
  if n == 1 or n == 2:
    return 1
  return fibTermNth(n-1) + fibTermNth(n-2)

def fibSeriesUpto(n:int):
  lst = []
  for i in range(1, n+1):
    lst.append(fibTermNth(i))
  return lst

print(fibSeriesUpto(7))