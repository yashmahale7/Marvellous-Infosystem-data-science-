from functools import reduce

checkeven = lambda No : (No % 2 == 0)

increment = lambda No : No+1

Summation = lambda A,B : A+B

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