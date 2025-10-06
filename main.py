def addmultiplenumbers(numbers):
  return sum(numbers)

def multiplymultiplenumbers(numbers):
  result = 1
  for number in numbers:
    result = result * number
  return result 

def isiteven(num):
  if isinstance(num,int):
    return num % 2 == 0
  return False 

def isitaninteger(num):
   if isinstance(num,int):
     return True 
   return False 


def main():
  print("Hello learners!")
  print(addmultiplenumbers([2,3,-4,5]))
  print(multiplymultiplenumbers([2,3,-4,5]))
  print(isiteven(-3))
  print (isitaninteger(7.3))

if __name__=="__main__":
  main()