# AI-Powered Personal Finance Advisor

A Python console application that combines **rule-based financial analysis** with **Generative AI** to provide personalized financial insights and practical recommendations.

## Features

- Calculates monthly surplus and savings rate from income and expenses
- Analyzes fixed and variable spending
- Flags high variable spending based on financial thresholds
- Recommends an emergency fund target based on fixed expenses
- Tracks progress toward a user-defined savings goal
- Supports priorities such as emergency funds, debt payoff, vacation savings, and investment building
- Uses rule-based logic for transparent financial calculations
- Uses Generative AI to generate personalized financial summaries
- Parses flexible savings goal input using regex

## Tech Stack

- Python 3
- Anthropic Python SDK
- Claude API
- `re` (regex) for parsing free-text goal input
- Environment Variables

## How It Works

1. The user enters monthly income, fixed expenses, variable expenses, and current savings.
2. The user can optionally enter a savings goal, such as `100000 in 6 months`.
3. The user selects financial priorities.
4. The rule-based engine calculates financial metrics such as:
   - Monthly surplus
   - Savings rate
   - Variable spending ratio
   - Emergency fund target
   - Savings goal feasibility
5. The calculated financial insights are sent to the Generative AI layer.
6. Claude generates a personalized natural-language financial summary and practical next steps.

## Project Architecture

```text
User Financial Input
        ↓
Rule-Based Analysis
(Calculations + Financial Thresholds)
        ↓
Structured Financial Insights
        ↓
Generative AI (Claude API)
        ↓
Personalized Financial Summary
