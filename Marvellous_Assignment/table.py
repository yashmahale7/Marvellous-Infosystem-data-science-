def printtable(no):
    for i in range (1,11):
        print(no * i)

def main ():
    number = int(input("Enter the Number:"))
    printtable(number)

if __name__=="__main__":
    main()