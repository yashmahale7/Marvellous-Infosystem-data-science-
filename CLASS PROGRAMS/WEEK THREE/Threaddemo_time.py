import threading
import time

def sumeven(no):
    sum = 0
    for i in range (2,no,2):
        sum = sum + 1
    print("Sum of even elements",sum )

def sumodd(no):
    
    sum = 0
    for i in range (1,no,1):
        sum = sum + 1
    print("Sum of odd elements",sum)


def main():
    start_time = time.perf_counter()
    sumeven(10000000)
    sumodd(10000000)

    end_time = time.perf_counter()

    print(f"time required :{end_time - start_time:.4f }")


if __name__=="__main__":
    main()