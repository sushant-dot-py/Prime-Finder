# 🚀 Quick Start Guide - Created by Sushant

## Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone <repository-url>
cd repo
```

### 2️⃣ Create Virtual Environment (Optional but Recommended)
```bash
# On Windows:
python -m venv venv
venv\Scripts\activate

# On macOS/Linux:
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application
```bash
python app.py
```

---

## 💡 Why This Design?

✨ **Minimal Terminal Interactions**: Menu-driven system means each action is discrete
🎨 **Beautiful Highlights**: Rich library provides gorgeous colored output
📊 **Clean Display**: Output stays organized without scrolling chaos
⚡ **Fast Execution**: Only one interaction per analysis
🔢 **Comprehensive**: All number theory features in one place

---

## 📁 Project Structure

```
repo/
├── app.py                 # 🎯 Main application (START HERE!)
├── prime_finder.py        # Old module (for reference)
├── main.py               # Original script
├── requirements.txt      # Dependencies
├── .gitignore           # Git configuration
├── README.md            # Full documentation
└── SETUP.md             # This file
```

---

## 🎯 Features at a Glance

| Feature | Input | Output |
|---------|-------|--------|
| Prime Check | Single number | ✅/❌ with highlight |
| Range Primes | Start, End | List of primes found |
| Factorization | Number | Prime factors |
| Factor List | Number | All divisors |
| Special Numbers | Number | Armstrong, Palindrome, Perfect |
| GCD/LCM | Two numbers | GCD & LCM values |
| Fibonacci | Count | Series up to N terms |
| Full Analysis | Number | Complete number profile |

---

## 💻 Example Usage

```
🔢 PRIME NUMBER & NUMBER THEORY ANALYZER 🔢
✨ Created by: Sushant ✨

🎯 MAIN MENU 🎯

1️⃣  Check if number is PRIME
2️⃣  Find PRIMES in range
...
9️⃣  EXIT

🎯 Select option (1-9): 1
Enter number: 17
✅ 17 is PRIME! 🎉
```

---

## 🔧 Troubleshooting

**Q: ModuleNotFoundError for 'rich'?**
```bash
pip install -r requirements.txt
```

**Q: Python not found?**
- Make sure Python 3.7+ is installed
- Add Python to PATH

**Q: Virtual environment not activating?**
- Ensure you're in the correct directory
- Try: `python -m venv venv` first

---

## 👨‍💻 Creator

**Sushant** - Built with ❤️ for number theory enthusiasts and programmers

v2.0 - April 2026

---

**Happy exploring! 🎊**
