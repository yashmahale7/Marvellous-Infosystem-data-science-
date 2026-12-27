import time
import os 

def SumCube(No):
    Sum = 0
    print("Pid is :",os.getpid())
    for i in range(1,No+1):
        Sum = Sum + (i**3)
    return Sum

def main ():
    Start_time= time.perf_counter()

    Data = [10000000,20000000,30000000,40000000,50000000]
    Result=[]

    for no in Data:
        Ret = SumCube(no)
        Result.append(Ret)
    print(Result)

    End_time= time.perf_counter()

    print(f"Time REquired {End_time-Start_time:.4f}")


if __name__=="__main__":
    main()


