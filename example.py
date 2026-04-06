#!/usr/bin/env python3
"""
Example usage of the Compound Interest Calculator
"""

from compound_interest import (
    CompoundInterestCalculator,
    InvestmentComparator,
    print_breakdown,
    print_comparison
)


def main():
    print("\n" + "="*70)
    print("COMPOUND INTEREST CALCULATOR - EXAMPLE USAGE".center(70))
    print("="*70)

    # Example 1: Simple calculation
    print("\n--- Example 1: Simple Compound Interest Calculation ---")
    calc = CompoundInterestCalculator(
        principal=10000,
        annual_rate=5,
        compounds_per_year=12
    )

    breakdown = calc.get_breakdown(10)
    print_breakdown(breakdown, "10-Year Investment at 5%")

    # Example 2: Growth schedule
    print("\n--- Example 2: Year-by-Year Growth Schedule ---")
    schedule = calc.get_growth_schedule(years=10, intervals=10)
    print(f"{'Year':<8} {'Amount':<20} {'Interest Earned':<20}")
    print("-" * 50)
    for entry in schedule:
        print(f"{entry['year']:<8.1f} ${entry['amount']:<19,.2f} ${entry['interest_earned']:<19,.2f}")

    # Example 3: Scenario comparison
    print("\n--- Example 3: Investment Scenario Comparison ---")
    comparator = InvestmentComparator()

    # Add different investment scenarios
    scenarios = [
        ("Savings Account", 10000, 0.5, 12),
        ("Conservative Bond", 10000, 3.0, 12),
        ("Balanced Portfolio", 10000, 5.0, 12),
        ("Growth Stock Index", 10000, 8.0, 12),
        ("Aggressive Growth", 10000, 10.0, 12),
    ]

    for name, principal, rate, compounds in scenarios:
        comparator.add_scenario(name, principal, rate, compounds)

    # Compare after 5, 10, and 20 years
    for years in [5, 10, 20]:
        results = comparator.compare(years)
        print(f"\nComparison after {years} years:")
        print_comparison(results)

    # Example 4: Find best scenario
    print("\n--- Example 4: Best Scenario Analysis ---")
    best_name, best_result = comparator.find_best_scenario(20)
    print(f"Best scenario after 20 years: {best_name}")
    print_breakdown(best_result, best_name)


if __name__ == "__main__":
    main()
