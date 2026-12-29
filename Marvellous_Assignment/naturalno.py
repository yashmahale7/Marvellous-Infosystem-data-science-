def sumofnatural(No):
    sum = 0
    for i in range(1,No+1):
        sum = sum + i
    return sum

def main():
    No = int(input("Enter the Number :"))
    Ret = sumofnatural(No)
    print("Output is :",Ret)


if __name__=="__main__":
    main() 
    