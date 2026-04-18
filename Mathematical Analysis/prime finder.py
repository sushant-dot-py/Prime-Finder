"""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║           🔢 PRIME NUMBER & NUMBER THEORY ANALYZER 🔢                    ║
║                                                                           ║
║          Advanced Mathematical Analysis & Computation Tool v2.0          ║
║                                                                           ║
║  A comprehensive Python application for analyzing numbers and exploring  ║
║  various mathematical properties including primality, factorization,    ║
║  and special number classifications.                                     ║
║                                                                           ║
║  Features:                                                               ║
║  • Prime number checking & generation                                   ║
║  • Prime factorization                                                  ║
║  • Factor analysis & GCD/LCM calculation                                ║
║  • Special numbers: Armstrong, Palindrome, Harshad, Perfect             ║
║  • Fibonacci sequence generation                                        ║
║  • Digital root & digit sum computation                                 ║
║  • Number classification (Even/Odd, Abundant/Deficient/Perfect)        ║
║                                                                           ║
║  Author: Number Theory Lab                                              ║
║  Version: 2.0                                                            ║
║  Date: April 2026                                                        ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
"""

import math
from typing import List, Dict, Tuple

class NumberAnalyzer:
    """Comprehensive Number Theory & Analysis Tool"""
    
    @staticmethod
    def is_prime(n: int) -> bool:
        """Check if number is prime - O(sqrt n) complexity"""
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    @staticmethod
    def get_factors(n: int) -> List[int]:
        """Get all factors of number"""
        if n <= 0:
            return []
        factors = []
        for i in range(1, int(math.sqrt(abs(n))) + 1):
            if n % i == 0:
                factors.append(i)
                if i != n // i:
                    factors.append(n // i)
        return sorted(factors)
    
    @staticmethod
    def is_perfect_square(n: int) -> bool:
        """Check if number is perfect square"""
        if n < 0:
            return False
        root = int(math.sqrt(n))
        return root * root == n
    
    @staticmethod
    def get_primes_up_to(limit: int) -> List[int]:
        """Get all primes up to limit using Sieve"""
        if limit < 2:
            return []
        
        sieve = [True] * (limit + 1)
        sieve[0] = sieve[1] = False
        
        for i in range(2, int(math.sqrt(limit)) + 1):
            if sieve[i]:
                for j in range(i * i, limit + 1, i):
                    sieve[j] = False
        
        return [i for i in range(limit + 1) if sieve[i]]
    
    @staticmethod
    def is_even_odd(n: int) -> str:
        """Check if number is even or odd"""
        return "EVEN" if n % 2 == 0 else "ODD"
    
    @staticmethod
    def sum_of_digits(n: int) -> int:
        """Calculate sum of all digits"""
        return sum(int(digit) for digit in str(abs(n)))
    
    @staticmethod
    def is_armstrong(n: int) -> bool:
        """Check if number is Armstrong (narcissistic) number"""
        if n < 0:
            return False
        digits = str(n)
        num_digits = len(digits)
        total = sum(int(digit) ** num_digits for digit in digits)
        return total == n
    
    @staticmethod
    def is_palindrome(n: int) -> bool:
        """Check if number is palindrome"""
        s = str(abs(n))
        return s == s[::-1]
    
    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Calculate Greatest Common Divisor"""
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a
    
    @staticmethod
    def lcm(a: int, b: int) -> int:
        """Calculate Least Common Multiple"""
        return abs(a * b) // NumberAnalyzer.gcd(a, b)
    
    @staticmethod
    def is_perfect_number(n: int) -> bool:
        """Check if sum of proper factors equals number"""
        if n <= 0:
            return False
        factors = NumberAnalyzer.get_factors(n)
        factors.remove(n)  # Remove the number itself
        return sum(factors) == n
    
    @staticmethod
    def fibonacci_sequence(limit: int) -> List[int]:
        """Generate Fibonacci sequence up to limit"""
        if limit < 1:
            return []
        seq = [1, 1]
        while seq[-1] < limit:
            seq.append(seq[-1] + seq[-2])
        return [x for x in seq if x <= limit]
    
    @staticmethod
    def prime_factorization(n: int) -> Dict[int, int]:
        """Get prime factorization"""
        if n < 2:
            return {}
        factors = {}
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors[d] = factors.get(d, 0) + 1
                n //= d
            d += 1
        if n > 1:
            factors[n] = 1
        return factors
    
    @staticmethod
    def digital_root(n: int) -> int:
        """Keep summing digits until single digit"""
        n = abs(n)
        while n >= 10:
            n = sum(int(digit) for digit in str(n))
        return n
    
    @staticmethod
    def is_abundant_deficient(n: int) -> str:
        """Check if number is abundant or deficient"""
        if n <= 0:
            return "INVALID"
        factors = NumberAnalyzer.get_factors(n)
        factors.remove(n)
        factor_sum = sum(factors)
        
        if factor_sum > n:
            return f"ABUNDANT (sum={factor_sum})"
        elif factor_sum < n:
            return f"DEFICIENT (sum={factor_sum})"
        else:
            return f"PERFECT (sum={factor_sum})"
    
    @staticmethod
    def is_harshad(n: int) -> bool:
        """Check if number is divisible by sum of its digits"""
        if n <= 0:
            return False
        digit_sum = NumberAnalyzer.sum_of_digits(n)
        return n % digit_sum == 0


def main():
    """Interactive Number Analysis Tool"""
    analyzer = NumberAnalyzer()
    
    print("\n" + "="*70)
    print("   ╔══════════════════════════════════════════════════════════════════╗")
    print("   ║       🔢 PRIME NUMBER & NUMBER THEORY ANALYZER 🔢               ║")
    print("   ║           Advanced Mathematical Analysis Tool v2.0             ║")
    print("   ╚══════════════════════════════════════════════════════════════════╝")
    print("="*70)
    
    while True:
        print("\n" + "-"*60)
        print("1.  Check if Prime")
        print("2.  Get All Factors")
        print("3.  Check Perfect Square")
        print("4.  Get Primes Up To N")
        print("5.  Even or Odd")
        print("6.  Sum of Digits")
        print("7.  Armstrong Number")
        print("8.  Palindrome Number")
        print("9.  GCD & LCM of Two Numbers")
        print("10. Perfect Number")
        print("11. Fibonacci Sequence")
        print("12. Prime Factorization")
        print("13. Digital Root")
        print("14. Abundant/Deficient/Perfect")
        print("15. Harshad Number")
        print("16. Exit")
        print("-"*60)
        
        choice = input("\nChoose option (1-16): ").strip()
        
        try:
            if choice == "1":
                num = int(input("Enter number: "))
                result = analyzer.is_prime(num)
                print(f"✓ {num} is {'PRIME' if result else 'NOT PRIME'}")
            
            elif choice == "2":
                num = int(input("Enter number: "))
                factors = analyzer.get_factors(num)
                print(f"✓ Factors of {num}: {factors}")
            
            elif choice == "3":
                num = int(input("Enter number: "))
                result = analyzer.is_perfect_square(num)
                print(f"✓ {num} is {'a PERFECT SQUARE' if result else 'NOT a perfect square'}")
            
            elif choice == "4":
                limit = int(input("Enter limit: "))
                primes = analyzer.get_primes_up_to(limit)
                print(f"✓ Primes up to {limit}:")
                print(f"  {primes}")
                print(f"  Total: {len(primes)} primes")
            
            elif choice == "5":
                num = int(input("Enter number: "))
                result = analyzer.is_even_odd(num)
                print(f"✓ {num} is {result}")
            
            elif choice == "6":
                num = int(input("Enter number: "))
                result = analyzer.sum_of_digits(num)
                print(f"✓ Sum of digits of {num}: {result}")
            
            elif choice == "7":
                num = int(input("Enter number: "))
                result = analyzer.is_armstrong(num)
                print(f"✓ {num} is {'an ARMSTRONG' if result else 'NOT an Armstrong'} number")
            
            elif choice == "8":
                num = int(input("Enter number: "))
                result = analyzer.is_palindrome(num)
                print(f"✓ {num} is {'a PALINDROME' if result else 'NOT a palindrome'}")
            
            elif choice == "9":
                a = int(input("Enter first number: "))
                b = int(input("Enter second number: "))
                gcd_result = analyzer.gcd(a, b)
                lcm_result = analyzer.lcm(a, b)
                print(f"✓ GCD of {a} and {b}: {gcd_result}")
                print(f"✓ LCM of {a} and {b}: {lcm_result}")
            
            elif choice == "10":
                num = int(input("Enter number: "))
                result = analyzer.is_perfect_number(num)
                print(f"✓ {num} is {'a PERFECT' if result else 'NOT a perfect'} number")
            
            elif choice == "11":
                limit = int(input("Enter limit: "))
                seq = analyzer.fibonacci_sequence(limit)
                print(f"✓ Fibonacci sequence up to {limit}:")
                print(f"  {seq}")
            
            elif choice == "12":
                num = int(input("Enter number: "))
                factors = analyzer.prime_factorization(num)
                if factors:
                    factorization = " × ".join([f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(factors.items())])
                    print(f"✓ Prime factorization of {num}: {factorization}")
                else:
                    print(f"✓ {num} has no prime factors")
            
            elif choice == "13":
                num = int(input("Enter number: "))
                result = analyzer.digital_root(num)
                print(f"✓ Digital root of {num}: {result}")
            
            elif choice == "14":
                num = int(input("Enter number: "))
                result = analyzer.is_abundant_deficient(num)
                print(f"✓ {num} is {result}")
            
            elif choice == "15":
                num = int(input("Enter number: "))
                result = analyzer.is_harshad(num)
                print(f"✓ {num} is {'a HARSHAD' if result else 'NOT a Harshad'} number")
            
            elif choice == "16":
                print("\n👋 Goodbye! Thanks for using Number Analyzer!")
                break
            
            else:
                print("❌ Invalid choice! Please choose 1-16")
        
        except ValueError:
            print("❌ Invalid input! Please enter valid numbers")
        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()