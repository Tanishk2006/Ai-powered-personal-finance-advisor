import os
import re

try:
    from anthropic import Anthropic
except ImportError:
    Anthropic = None


def get_user_input():
    print("=== Personal Finance Tip Generator ===")
    income = float(input("Enter your monthly income (after tax): ₹"))
    fixed = float(input("Enter your fixed monthly expenses: ₹"))
    variable = float(input("Enter your variable monthly spending: ₹"))
    savings = float(input("Enter your current savings: ₹"))

    goal_input = input("Enter your savings goal (e.g., 100000 in 6 months), or leave blank: ").strip()
    goal_amount = goal_months = None

    if goal_input:
        numbers = re.findall(r"\d+(?:\.\d+)?", goal_input)
        if len(numbers) >= 2:
            goal_amount = float(numbers[0])
            goal_months = float(numbers[1])
        else:
            print("⚠️ Invalid goal format. Ignoring savings goal.")

    print("\nSelect your financial priorities (comma separated):")
    print("1. Emergency Fund\n2. Pay off Debt\n3. Save for Vacation\n4. Build Investment Portfolio")
    choices = input("Enter choices (e.g., 1,3): ")

    priority_map = {
        "1": "Emergency Fund",
        "2": "Pay off Debt",
        "3": "Save for Vacation",
        "4": "Build Investment Portfolio",
    }

    priorities = [
        priority_map[p.strip()]
        for p in choices.split(",")
        if p.strip() in priority_map
    ]

    return {
        "income": income, "fixed": fixed, "variable": variable,
        "savings": savings, "goal_amount": goal_amount,
        "goal_months": goal_months, "priorities": priorities,
    }


def analyze_finances(data):
    income, fixed, variable = data["income"], data["fixed"], data["variable"]
    surplus = income - (fixed + variable)
    savings_rate = (surplus / income * 100) if income else 0
    variable_ratio = (variable / income * 100) if income else 0
    emergency_fund_needed = 3 * fixed

    insights = []

    if savings_rate >= 20:
        insights.append(f"Savings rate is {savings_rate:.1f}%, above the 20% target.")
    elif savings_rate > 0:
        insights.append(f"Savings rate is {savings_rate:.1f}%, below the 20% target.")
    else:
        insights.append("Expenses exceed income, resulting in a negative monthly surplus.")

    if variable_ratio > 30:
        insights.append(f"Variable spending is {variable_ratio:.1f}% of income, above the 30% guideline.")
    else:
        insights.append(f"Variable spending is {variable_ratio:.1f}% of income, within the 30% guideline.")

    if "Emergency Fund" in data["priorities"]:
        if data["savings"] < emergency_fund_needed:
            insights.append(f"Emergency fund target is ₹{emergency_fund_needed:.0f}.")
        else:
            insights.append("Current savings meet the emergency fund target.")

    monthly_goal = None
    goal_status = None

    if data["goal_amount"] and data["goal_months"]:
        monthly_goal = data["goal_amount"] / data["goal_months"]
        if surplus >= monthly_goal:
            goal_status = "on track"
            insights.append("The savings goal is currently on track.")
        else:
            goal_status = "behind target"
            insights.append(
                f"₹{monthly_goal:.0f}/month is required for the goal, "
                f"but current surplus is ₹{surplus:.0f}."
            )

    return {
        "surplus": surplus,
        "savings_rate": savings_rate,
        "variable_ratio": variable_ratio,
        "emergency_fund_needed": emergency_fund_needed,
        "monthly_goal": monthly_goal,
        "goal_status": goal_status,
        "insights": insights,
    }


def print_rule_based_analysis(data, analysis):
    print("\n=== Rule-Based Financial Analysis ===")
    for insight in analysis["insights"]:
        print(f"• {insight}")

    print(f"\n📊 Surplus per month: ₹{analysis['surplus']:.0f}")
    print(f"💰 Total Current Savings: ₹{data['savings']:.0f}")


def generate_ai_summary(data, analysis):
    """Uses Claude API to explain calculated results in natural language."""

    if Anthropic is None:
        return "AI summary unavailable: install dependencies using pip install -r requirements.txt"

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        return (
            "AI summary unavailable: ANTHROPIC_API_KEY is not set. "
            "The rule-based analysis above still works normally."
        )

    prompt = f"""
You are a helpful personal finance assistant. Using ONLY the data below,
write a concise, easy-to-understand personalized summary with 3 to 5 practical next steps.

Do not invent facts, guarantee outcomes, or provide professional financial advice.

Financial data:
Income: ₹{data['income']:.0f}
Fixed expenses: ₹{data['fixed']:.0f}
Variable expenses: ₹{data['variable']:.0f}
Current savings: ₹{data['savings']:.0f}
Priorities: {", ".join(data["priorities"]) or "None"}
Goal amount: {data['goal_amount']}
Goal timeline: {data['goal_months']} months

Calculated analysis:
Monthly surplus: ₹{analysis['surplus']:.0f}
Savings rate: {analysis['savings_rate']:.1f}%
Variable spending ratio: {analysis['variable_ratio']:.1f}%
Emergency fund target: ₹{analysis['emergency_fund_needed']:.0f}
Goal status: {analysis['goal_status'] or "No goal provided"}
"""

    try:
        client = Anthropic(api_key=api_key)
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=600,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(
            block.text for block in response.content if hasattr(block, "text")
        )
    except Exception as error:
        return f"AI summary could not be generated: {error}"


def main():
    user_data = get_user_input()

    # Step 1: deterministic rule-based analysis
    analysis = analyze_finances(user_data)
    print_rule_based_analysis(user_data, analysis)

    # Step 2: Generative AI explanation
    print("\n=== Generative AI Personalized Summary ===")
    print(generate_ai_summary(user_data, analysis))


if __name__ == "__main__":
    main()
