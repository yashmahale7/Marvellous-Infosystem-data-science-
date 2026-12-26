import arithmatic as ar

def main():
    Value1=int(input("Enter First No:"))
    Value2=int(input("Enter Second No:"))

    Ans = ar.addition(Value1,Value2 )
    print("Addition is:",Ans)

    Ans = ar.substraction(Value1,Value2 )
    print("Subtraction is:",Ans)

if __name__=="__main__":
    main()
     