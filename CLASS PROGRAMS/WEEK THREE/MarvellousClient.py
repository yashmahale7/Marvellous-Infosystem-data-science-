from MarvellousTools import *


Checkeven = lambda No : No % 2 ==0

Increment = lambda No : No + 1

Addition = lambda Ret,no : Ret + no


def main():
    Data=[1,2,3,4,5,6,7,8,9,10]

    print("Input Data:",Data)

    FData = list(filterX(Checkeven, Data))   #[2,4,6,8]
    print("Data after filter:",FData)

    MData = list(MapX(Increment , FData))  #[3,5,7,9]
    print("Data after Map :",MData)

    RData= reduceX(Addition,MData )
    print("Data after Reduce:",RData)
if __name__=="__main__":
    main()