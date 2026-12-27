import threading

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
    sumeven(9000000000)
    sumodd(9000000000)
    


if __name__=="__main__":
    main()