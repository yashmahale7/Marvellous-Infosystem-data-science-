import multiprocessing
import os 

def sumeven(no):
    print("sumeven process started with pid:",os.getpid() )
    print("pid of parent of sumeven is :",os.getppid() )

def sumodd(no):
    print("sumodd process started with pid:",os.getpid() )
    print("pid of parent of sumodd is :",os.getppid())



def main():
    
    print("main process started with pid is :",os.getpid())

    print("parent process of main process is:",os.getppid())

    t1=multiprocessing.Process(target=sumeven , args=(90000000,))
    t2=multiprocessing.Process(target=sumodd , args=(90000000,))

    t1.start()
    t2.start()

    t1.join()  
    t2.join()

    print("main thread terminated")


if __name__=="__main__":
    main()