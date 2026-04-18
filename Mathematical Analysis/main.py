def find_primes(start, end):
    """Find all prime numbers between start and end (inclusive)"""
    primes = []
    
    for num in range(max(2, start), end + 1):
        is_prime = True
        
        # Check if num is divisible by any number from 2 to sqrt(num)
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        
        if is_prime:
            primes.append(num)
    
    return primes


# Get user input
start = int(input("Enter the start of range: "))
end = int(input("Enter the end of range: "))

# Find and display primes
result = find_primes(start, end)
print(f"Prime numbers between {start} and {end}: {result}")