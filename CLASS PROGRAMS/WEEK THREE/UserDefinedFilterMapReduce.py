def Checkeven (No) :
    return No % 2 ==0

def Increment(No):
    return No + 1

def Addition (Ret,no):
    return Ret + no

def filterX (Task , Elements) :
    Result=[]

    for no in Elements:
        Ret = Task(no)

        if(Ret==True):
            Result.append(no)

    return Result

def MapX(Task , Elements):
    Result = []
    for no in  Elements:
        Ret = Task(no)
        Result.append(Ret)

    return Result

def reduceX(Task , Elements):
    Ret = 0
    for no in Elements :
        Ret = Task (Ret, no )

    return Ret
        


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