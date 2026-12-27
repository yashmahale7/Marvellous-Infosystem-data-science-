def main():
    ans = 0
    try:
        print("Enter First No :")
        No1 = int(input())

        print("Enter Second No:")
        No2=int(input())

        ans = No1 /No2
    except ZeroDivisionError:
        print("unable to divide by zero")
    except ValueError:
        print("unable to divide by non integer")

    else:
        print("Division is:",ans)

    finally:
        print("Inside finally block")


if __name__=="__main__":
    main()