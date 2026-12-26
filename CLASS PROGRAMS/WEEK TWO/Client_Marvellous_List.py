import Marvellous_list

def main():
     
    Data=[]
    Size=int(input("Enter Number of Elements:"))

    print("Please Enter Elements")

    for i in range(Size):
        No=int(input())
        Data.append(No)

    sum = Marvellous_list.summation(Data)
    print("summation is :", sum)

    

if __name__=="__main__":
    main()
    