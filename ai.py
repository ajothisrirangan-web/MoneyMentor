# personal_finance_chatbot.py
from datetime import datetime
from typing import List, Dict, Optional

# --------------------
# Core Finance Helpers
# --------------------
def savings_split(income: float, expenses: float) -> Dict[str, float]:
    """Return a 50/30/20 style split."""
    needs = min(expenses, income)
    wants = round(income * 0.3, 2)
    saving = max(0.0, income - (needs + wants))
    return {"needs": round(needs, 2), "wants": wants, "saving": round(saving, 2)}

def tax_estimator(income: float, deductions: float = 0) -> Dict[str, float]:
    """Simple Indian FY25 slabs example (can adjust for your country)."""
    taxable = max(income - deductions, 0)
    if taxable <= 250000:
        tax = 0
    elif taxable <= 500000:
        tax = 0.05 * (taxable - 250000)
    elif taxable <= 1000000:
        tax = 12500 + 0.2 * (taxable - 500000)
    else:
        tax = 112500 + 0.3 * (taxable - 1000000)
    return {"taxable_income": taxable, "estimated_tax": round(tax, 2)}

def investment_projection(contribution: float, years: int, rate: float = 0.08) -> float:
    """Future value of SIP with compounding."""
    months = years * 12
    if rate <= 0:
        return round(contribution * months, 2)
    fv = contribution * (((1 + rate / 12) ** months - 1) / (rate / 12)) * (1 + rate / 12)
    return round(fv, 2)

# --------------------
# Simple Chatbot Engine
# --------------------
def chat_loop():
    print("🤖 FinChat AI: Hello! I can help with savings, taxes, and investing.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip().lower()
        if user_input in ["exit", "quit", "bye"]:
            print("🤖 FinChat AI: Goodbye! Stay financially smart 💰")
            break

        if "emergency" in user_input:
            print("🤖 Rule of thumb: build 3–6 months of expenses as an emergency fund.")
        elif "tax" in user_input:
            try:
                income = float(input("Enter your annual income: "))
                deductions = float(input("Enter deductions (if any): "))
                result = tax_estimator(income, deductions)
                print(f"🤖 Taxable Income: ₹{result['taxable_income']}, "
                      f"Estimated Tax: ₹{result['estimated_tax']}")
            except ValueError:
                print("🤖 Please enter valid numbers.")
        elif "invest" in user_input or "sip" in user_input:
            try:
                monthly = float(input("Enter monthly investment: "))
                years = int(input("Enter number of years: "))
                future = investment_projection(monthly, years)
                print(f"🤖 Future Value: ₹{future}")
            except ValueError:
                print("🤖 Please enter valid numbers.")
        elif "plan" in user_input or "budget" in user_input:
            try:
                income = float(input("Enter your monthly income: "))
                expense = float(input("Enter your monthly expenses: "))
                split = savings_split(income, expense)
                print(f"🤖 Suggested split → Needs: ₹{split['needs']}, "
                      f"Wants: ₹{split['wants']}, Savings: ₹{split['saving']}")
            except ValueError:
                print("🤖 Please enter valid numbers.")
        else:
            print("🤖 I can help with:\n- Emergency fund\n- Tax estimation\n- SIP investment\n- Budget planning")

# --------------------
# Run
# --------------------
if __name__ == "__main__":
    chat_loop()

