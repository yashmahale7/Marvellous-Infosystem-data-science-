def checkeven(No):
    if(No % 2 == 0 ):
        return True
    else:
        return False

Result = checkeven(11)

print(Result)

if(Result==True):
    print("It Is Even Number")
else:
    print("It Is Odd Number") 