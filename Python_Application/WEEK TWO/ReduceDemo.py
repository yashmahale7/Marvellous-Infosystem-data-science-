from functools import reduce

def checkeven(No):
    return (No % 2 == 0)

def increment(No):
    return No+1

def Summation(A,B):
    return A+B

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    FData = list(filter(checkeven,Data))
    print("Data After filter:",FData)

    MData = list(map(increment,FData))
    print("Data After Map:",MData)

    RData = reduce(Summation,MData)
    print("Data agter Reduce :",RData)
if __name__=="__main__":
    main()