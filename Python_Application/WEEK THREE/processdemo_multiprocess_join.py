import time
import multiprocessing

def sumeven(no):
    sum = 0
    print("Sumeven thread started")
    for i in range (2,no,2):
        sum = sum + 1
    print("Sum of even elements",sum )

def sumodd(no):
    
    sum = 0
    print("Sumodd thread started")
    for i in range (1,no,1):
        sum = sum + 1
    print("Sum of odd elements",sum)


def main():
    print("main thread started")
    start_time = time.perf_counter()

    t1=multiprocessing.Process(target=sumeven , args=(90000000,))
    t2=multiprocessing.Process(target=sumodd , args=(90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    end_time = time.perf_counter()

    print(f"time required :{end_time - start_time: }")

    print("main thread terminated")


if __name__=="__main__":
    main()