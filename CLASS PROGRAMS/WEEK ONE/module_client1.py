import arithmatic

def main():
    Value1=int(input("Enter First No:"))
    Value2=int(input("Enter Second No:"))

    Ans = arithmatic.addition(Value1,Value2 )
    print("Addition is:",Ans)

    Ans = arithmatic.substraction(Value1,Value2 )
    print("Subtraction is:",Ans)

if __name__=="__main__":
    main()
     