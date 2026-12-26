def Summation(Values):
    print("Values From Summation Function:",Values)


def main():
     
    Data=[]
    Size=int(input("Enter Number of Elements:"))

    print("Please Enter Elements")

    for i in range(Size):
        No=int(input())
        Data.append(No)

    Summation(Data)

if __name__=="__main__":
    main()