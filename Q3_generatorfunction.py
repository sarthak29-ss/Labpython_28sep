#write a generator function countdown(n) that yields numbers from n down to 1. use a loop to print all the numbers.
# def countdown(n):
#     while n >= 1:
#       yield n
#       n -= 1

# for number in countdown(6):
#     print (number)

#if countdown(10)    
def countdown(n):
     while n >= 1:
       yield n
       n -= 1

for number in countdown(10):
    print (number)