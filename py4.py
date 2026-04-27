n = int(input("enter a nummber"))
sum_digits=0
product_digits=1
temp=n
while temp>0:
    digit=temp%10
    sum_digits+=digit
    product_digits*=digit
    temp=temp//10
    if sum_digits==product_digits:
        print("spy number")
    else:
        print("not a spy number")


        day = int(input("enter day number: "))
        match day:
            case 1:
                print("monday")
            case 2:
                print("tuesday")
            case 3:
                print("wednesday")
            case 4:
                print("thursday")
            case 5:
                print("friday")
            case 6:
                print("saturday")
            case 7:
                print("sunday")
            case 8:
                print("invalid day")
        
