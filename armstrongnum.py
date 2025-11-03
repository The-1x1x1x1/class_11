n=int(input("enter a number"))

sum=0
temp=n
while temp>0:
    digit=temp%10
    sum+=digit**3
    temp //= 10

if n==sum:
    print("ts is an armstrong number")
else:
    print("ts aint an armstrong number")