def multiplication(No1,No2):
    Result=0
    Result=No1 * No2
    return Result

def main():

    Value1=int(input("Enter First No:"))
    Value2=int(input("Enter Second No:"))

    Multi = multiplication(Value1,Value2 )

    print("multiplication is:",Multi)

if __name__=="__main__":
    main()
     