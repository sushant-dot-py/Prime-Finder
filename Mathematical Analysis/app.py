"""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║           🔢 PRIME NUMBER & NUMBER THEORY ANALYZER 🔢                    ║
║                                                                           ║
║          Advanced Mathematical Analysis & Computation Tool v2.0          ║
║                                                                           ║
║         ✨ Created by: Sushant ✨                                         ║
║                                                                           ║
║  A comprehensive Python application for analyzing numbers and exploring  ║
║  various mathematical properties including primality, factorization,    ║
║  and special number classifications.                                     ║
║                                                                           ║
║  Minimize interactions, maximize results! 🚀                            ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
"""

import math
from typing import List, Dict, Tuple
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import print as rprint

console = Console()

class NumberAnalyzer:
    """Comprehensive Number Theory & Analysis Tool - Created by Sushant"""
    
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
        """Get all factors of a number"""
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
    def prime_factorization(n: int) -> List[int]:
        """Get prime factorization of a number"""
        if n < 2:
            return []
        factors = []
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors.append(d)
                n //= d
            d += 1
        if n > 1:
            factors.append(n)
        return factors
    
    @staticmethod
    def is_armstrong(n: int) -> bool:
        """Check if number is Armstrong (narcissistic)"""
        if n < 0:
            return False
        digits = str(n)
        power = len(digits)
        return sum(int(d) ** power for d in digits) == n
    
    @staticmethod
    def is_palindrome(n: int) -> bool:
        """Check if number is palindrome"""
        s = str(abs(n))
        return s == s[::-1]
    
    @staticmethod
    def is_perfect(n: int) -> bool:
        """Check if number is perfect (sum of proper divisors equals n)"""
        if n <= 1:
            return False
        divisors = NumberAnalyzer.get_factors(n)
        return sum(divisors[:-1]) == n
    
    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Calculate GCD using Euclidean algorithm"""
        while b:
            a, b = b, a % b
        return abs(a)
    
    @staticmethod
    def lcm(a: int, b: int) -> int:
        """Calculate LCM"""
        return abs(a * b) // NumberAnalyzer.gcd(a, b)
    
    @staticmethod
    def find_primes_range(start: int, end: int) -> List[int]:
        """Find all primes in a range"""
        primes = []
        for num in range(max(2, start), end + 1):
            if NumberAnalyzer.is_prime(num):
                primes.append(num)
        return primes
    
    @staticmethod
    def fibonacci_series(n: int) -> List[int]:
        """Generate Fibonacci series up to n terms"""
        if n <= 0:
            return []
        if n == 1:
            return [0]
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[-1] + fib[-2])
        return fib[:n]
    
    @staticmethod
    def digit_sum(n: int) -> int:
        """Calculate sum of digits"""
        return sum(int(d) for d in str(abs(n)))
    
    @staticmethod
    def digital_root(n: int) -> int:
        """Calculate digital root (repeat digit sum until single digit)"""
        n = abs(n)
        while n >= 10:
            n = NumberAnalyzer.digit_sum(n)
        return n


def print_header():
    """Print beautiful header with creator info"""
    header = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║           🔢 PRIME NUMBER & NUMBER THEORY ANALYZER 🔢                    ║
║                                                                           ║
║                    ✨ Created by: Sushant ✨                             ║
║                                                                           ║
║              Advanced Mathematical Analysis Tool v2.0                    ║
║                                                                           ║
║                   Minimize Interactions, Maximize Results!               ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
    """
    console.print(header, style="bold cyan")


def print_menu():
    """Print menu with minimal interactions"""
    menu_text = """
╭─────────────────────────────────────────────────────────────────╮
│                        🎯 MAIN MENU 🎯                          │
├─────────────────────────────────────────────────────────────────┤
│  1️⃣  Check if number is PRIME                                  │
│  2️⃣  Find PRIMES in range                                      │
│  3️⃣  Get PRIME FACTORIZATION                                   │
│  4️⃣  Find ALL FACTORS                                          │
│  5️⃣  Check SPECIAL NUMBERS (Armstrong, Palindrome, Perfect)   │
│  6️⃣  Calculate GCD & LCM                                       │
│  7️⃣  Generate FIBONACCI series                                │
│  8️⃣  Number ANALYSIS (digit sum, digital root, etc.)          │
│  9️⃣  EXIT                                                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
╰─────────────────────────────────────────────────────────────────╯
    """
    console.print(menu_text, style="bold yellow")


def check_prime():
    """Check if a number is prime"""
    try:
        num = int(console.input("[bold cyan]Enter number: [/bold cyan]"))
        result = NumberAnalyzer.is_prime(num)
        
        if result:
            msg = f"✅ {num} is PRIME! 🎉"
            console.print(Panel(msg, style="bold green", expand=False))
        else:
            msg = f"❌ {num} is NOT PRIME"
            console.print(Panel(msg, style="bold red", expand=False))
    except ValueError:
        console.print("[bold red]❌ Invalid input! Please enter a number.[/bold red]")


def find_primes_in_range():
    """Find primes in a given range"""
    try:
        start = int(console.input("[bold cyan]Start of range: [/bold cyan]"))
        end = int(console.input("[bold cyan]End of range: [/bold cyan]"))
        
        primes = NumberAnalyzer.find_primes_range(start, end)
        
        if primes:
            primes_str = ", ".join(map(str, primes))
            msg = f"Found {len(primes)} prime(s): {primes_str}"
            console.print(Panel(msg, style="bold green", expand=False))
        else:
            console.print("[bold yellow]⚠️  No primes found in this range.[/bold yellow]")
    except ValueError:
        console.print("[bold red]❌ Invalid input![/bold red]")


def prime_factorization():
    """Get prime factorization"""
    try:
        num = int(console.input("[bold cyan]Enter number: [/bold cyan]"))
        factors = NumberAnalyzer.prime_factorization(num)
        
        if factors:
            factors_str = " × ".join(map(str, factors))
            msg = f"{num} = {factors_str}"
            console.print(Panel(msg, style="bold green", expand=False))
        else:
            console.print("[bold yellow]⚠️  No prime factors (number is 1 or less).[/bold yellow]")
    except ValueError:
        console.print("[bold red]❌ Invalid input![/bold red]")


def all_factors():
    """Get all factors"""
    try:
        num = int(console.input("[bold cyan]Enter number: [/bold cyan]"))
        factors = NumberAnalyzer.get_factors(num)
        
        if factors:
            factors_str = ", ".join(map(str, factors))
            msg = f"Factors of {num}: {factors_str}"
            console.print(Panel(msg, style="bold cyan", expand=False))
        else:
            console.print("[bold yellow]⚠️  No factors found.[/bold yellow]")
    except ValueError:
        console.print("[bold red]❌ Invalid input![/bold red]")


def special_numbers():
    """Check for special numbers"""
    try:
        num = int(console.input("[bold cyan]Enter number: [/bold cyan]"))
        
        is_armstrong = NumberAnalyzer.is_armstrong(num)
        is_palindrome = NumberAnalyzer.is_palindrome(num)
        is_perfect = NumberAnalyzer.is_perfect(num)
        
        table = Table(title=f"🔍 Special Number Analysis for {num}", style="bold")
        table.add_column("Property", style="cyan")
        table.add_column("Result", style="yellow")
        
        table.add_row("Armstrong", "✅ YES" if is_armstrong else "❌ NO")
        table.add_row("Palindrome", "✅ YES" if is_palindrome else "❌ NO")
        table.add_row("Perfect", "✅ YES" if is_perfect else "❌ NO")
        
        console.print(table)
    except ValueError:
        console.print("[bold red]❌ Invalid input![/bold red]")


def gcd_lcm():
    """Calculate GCD and LCM"""
    try:
        a = int(console.input("[bold cyan]Enter first number: [/bold cyan]"))
        b = int(console.input("[bold cyan]Enter second number: [/bold cyan]"))
        
        gcd = NumberAnalyzer.gcd(a, b)
        lcm = NumberAnalyzer.lcm(a, b)
        
        table = Table(title=f"🔢 GCD & LCM for {a} and {b}", style="bold")
        table.add_column("Operation", style="cyan")
        table.add_column("Result", style="yellow")
        
        table.add_row("GCD", str(gcd))
        table.add_row("LCM", str(lcm))
        
        console.print(table)
    except ValueError:
        console.print("[bold red]❌ Invalid input![/bold red]")


def fibonacci():
    """Generate Fibonacci series"""
    try:
        n = int(console.input("[bold cyan]How many Fibonacci numbers? [/bold cyan]"))
        fib = NumberAnalyzer.fibonacci_series(n)
        
        if fib:
            fib_str = ", ".join(map(str, fib))
            msg = f"First {n} Fibonacci numbers:\n{fib_str}"
            console.print(Panel(msg, style="bold magenta", expand=False))
        else:
            console.print("[bold yellow]⚠️  Invalid input.[/bold yellow]")
    except ValueError:
        console.print("[bold red]❌ Invalid input![/bold red]")


def number_analysis():
    """Perform comprehensive number analysis"""
    try:
        num = int(console.input("[bold cyan]Enter number: [/bold cyan]"))
        
        digit_sum = NumberAnalyzer.digit_sum(num)
        digital_root = NumberAnalyzer.digital_root(num)
        is_even = num % 2 == 0
        
        table = Table(title=f"📊 Number Analysis for {num}", style="bold")
        table.add_column("Property", style="cyan")
        table.add_column("Value", style="yellow")
        
        table.add_row("Number", str(num))
        table.add_row("Is Even?", "✅ YES" if is_even else "❌ NO")
        table.add_row("Is Prime?", "✅ YES" if NumberAnalyzer.is_prime(num) else "❌ NO")
        table.add_row("Digit Sum", str(digit_sum))
        table.add_row("Digital Root", str(digital_root))
        table.add_row("Is Palindrome?", "✅ YES" if NumberAnalyzer.is_palindrome(num) else "❌ NO")
        
        console.print(table)
    except ValueError:
        console.print("[bold red]❌ Invalid input![/bold red]")


def main():
    """Main application loop - minimal interactions"""
    console.clear()
    print_header()
    
    while True:
        print_menu()
        
        try:
            choice = console.input("[bold cyan]🎯 Select option (1-9): [/bold cyan]").strip()
            
            if choice == '1':
                console.print()
                check_prime()
            elif choice == '2':
                console.print()
                find_primes_in_range()
            elif choice == '3':
                console.print()
                prime_factorization()
            elif choice == '4':
                console.print()
                all_factors()
            elif choice == '5':
                console.print()
                special_numbers()
            elif choice == '6':
                console.print()
                gcd_lcm()
            elif choice == '7':
                console.print()
                fibonacci()
            elif choice == '8':
                console.print()
                number_analysis()
            elif choice == '9':
                console.print(Panel("👋 Thanks for using Prime Number Analyzer!\n✨ Created by: Sushant ✨", 
                                   style="bold green", expand=False))
                break
            else:
                console.print("[bold red]❌ Invalid option! Please select 1-9.[/bold red]")
            
            console.print()
            input("\n[bold yellow]Press ENTER to continue...[/bold yellow]")
            console.clear()
            print_header()
            
        except KeyboardInterrupt:
            console.print("\n[bold yellow]👋 Goodbye![/bold yellow]")
            break
        except Exception as e:
            console.print(f"[bold red]❌ Error: {str(e)}[/bold red]")


if __name__ == "__main__":
    main()
