def Square(No):
    Ans = 0
    Ans = No * No
    return Ans

def main():
    No = int(input("Enter The No:"))
    Ans =  Square(No)

    print("Square is :",Ans)


if __name__ == "__main__":
    main()


