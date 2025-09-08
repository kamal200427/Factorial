num=int(input("enter the number="))
number=num
rev=0
while num>0:
  r=num%10
  rev=rev*10+r
  num=num//10
print(f"The palinndrome number of {number}={rev}")
  
