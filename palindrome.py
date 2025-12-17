n=int(input("enter number"))
num=n
reverse=0
while num>0:
    last_digit=num%10
    reverse=(reverse*10)+last_digit
    num=num//10
print(reverse)
print(num)
if(n==reverse):
    print("palindrome")
else:
    print("not palindrome")       
