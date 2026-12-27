def Cube(No):
    Ans = 0
    Ans = ( No * No) * No
    return Ans

def main():
    No = int(input("Enter the No :"))
    Ans = Cube(No)
    print("Cube is :",Ans)

if __name__=="__main__":
    main()