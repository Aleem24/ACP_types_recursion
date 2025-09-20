def negative_rec(n):
    if n < 0:
        return 
    
    print(n)
    negative_rec(n-1)

n = int(input("Enter the number: "))
negative_rec(n)