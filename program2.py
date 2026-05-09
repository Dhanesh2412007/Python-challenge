while True:
    n = int(input("\n Enter the Fibonacci sequence length to be generated: "))
    a = 0
    b = 1
    c = 0

    print(f"The fibonacci series with {n} terms :")
    for i in range(n):
        print(c,end = ",")
        a = b
        b = c
        c = a + b
    
