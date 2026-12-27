import sys

def main():
    if(len(sys.argv) ==1):
        print("unable to proceed")
        print("use of --h for getting help")
        print("use of --u for getting usage of file")
        return
    
    if(len(sys.argv) !=3):
        print("Invalid no of arguments")
        return

   
    No1=int(sys.argv[1])
    No2=int(sys.argv[2])

    ans = No1 /No2
    print("Division is:",ans)

if __name__=="__main__":
    main()