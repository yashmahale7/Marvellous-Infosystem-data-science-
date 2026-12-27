import sys

def main():
    if(len(sys.argv) ==1):
        print("unable to proceed")
        print("use of --h for getting help")
        print("use of --u for getting usage of file")
        return
    if (len(sys.argv)==2):
        if(sys.argv[1] =="--h" or sys.argv[1] =="--H"):
            print("for division enter two nos by separated by space")
            print(f"Example : python ,{sys.argv[0]} 21 7 ")
        elif (sys.argv[1]=="--u" or sys.argv[1]=="--U"):
            print(f"Example : python ,{sys.argv[0]} 21 7 ")
            print("First Argument :  Any integer")
            print("second Argument : Any cminteger")
            return
            
        else:
            print("invalid flag , please use valid flag, use--h or --u")
    if(len(sys.argv) !=3):
        print("Invalid no of arguments")
        return

    print("-"*39)
    print("--------Marvellous Infosystems---------")
    print("-"*39)
    No1=int(sys.argv[1])
    No2=int(sys.argv[2])

    ans = No1 /No2
    print("Division is:",ans)

    print("-"*39)
    print("---------------Thank You---------------")
    print("-"*39)

if __name__=="__main__":
    main()