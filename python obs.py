import math
n=int(input("enter a number"))
root = math.issqrt(n)
if root * root == n:
    print("perfect square")
else:
    print("not a perfect square")



    n=int(input("enter a number"))
    sum=0
    for i in range(1,n):
        if n%i==0:
            sum=sum+i
        if sum == n:
            print("prefect number")
        else:
            print("not a perfect number")


            n = int(input("enter the limit:"))
            for i in range(1,n+1):
                print(i,"square is",i*i)


                n = int(input("enter a number:"))
                temp=n
                sum=0
                digit=len(str(n))
                while temp>0:
                       digit=temp%10
                       sum=sum+(digit**digits)
                       temp=temp//10
                if sum == n:
                        print("armstrong numbetr")
                else:
                        print("not an armstrong number")



                        n = int(input("enter a number"))
                        temp=n
                        rev=0
                        while temp>0:
                            digit = temp%10
                            rev=rev * 10+digit
                            temp=temp//10
                            if rev == n:
                                print("palindrome number")
                            else:
                                print("not a palindrome number")
                                
