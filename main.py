def power_4(n): 
    count = 0 
    if (n &(~(n&(n-1)))) == n: 
        while(n > 1): 
            n = n >> 1
            count += 1 

        if count % 2 == 0: 
            return True 
        else: 
            return False 
        
number  =  int(input("Enter a number: ")) 

if power_4(number): 
    print(f"{number} is a power of 4") 

else: 
    print(f"{number} is not a power of 4") 

         