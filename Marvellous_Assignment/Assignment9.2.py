def ChkGreater (No1,No2):
    if (No1 > No2):
        print(No1,"Is Greater")
    else:
        print(No2,"Is Greater")

def main():
    No1 = int(input("Enter First No"))
    No2 = int(input("Enter Second NO"))

    ChkGreater(No1,No2)


if __name__ == "__main__":
    main()
