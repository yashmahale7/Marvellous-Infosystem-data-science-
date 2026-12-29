def Odd(No):
    for i in range(1,No+1,2):
        print(i, end=" ")

def main():
    value = int(input("Enter the Number:")) 
    Odd(value)

if __name__=="__main__":
    main()
    
