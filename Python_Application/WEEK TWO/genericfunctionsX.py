def addition(No1,No2):
    result=None
    result=No1+No2
    return result


def main():
    Ans=addition(10,11)
    print(Ans)

    Ans=addition(10.2,11.5)
    print(Ans)

    Ans=addition("Jay", "Ganesh")
    print(Ans)

if __name__=="__main__":
    main()