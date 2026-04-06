"""
Compound Interest Calculator Module
Provides tools for calculating compound interest and comparing investment scenarios.
"""

from typing import Dict, List, Tuple


class CompoundInterestCalculator:
    """Calculate compound interest and provide investment analysis."""

    def __init__(self, principal: float, annual_rate: float, compounds_per_year: int = 1):
        """
        Initialize the calculator.

        Args:
            principal: Initial investment amount
            annual_rate: Annual interest rate (as percentage, e.g., 5 for 5%)
            compounds_per_year: Number of times interest compounds per year
        """
        self.principal = principal
        self.annual_rate = annual_rate / 100  # Convert percentage to decimal
        self.compounds_per_year = compounds_per_year

    def calculate_final_amount(self, years: float) -> float:
        """
        Calculate the final amount using compound interest formula.
        A = P(1 + r/n)^(nt)

        Args:
            years: Number of years

        Returns:
            Final amount after compound interest
        """
        return self.principal * (
            (1 + self.annual_rate / self.compounds_per_year) **
            (self.compounds_per_year * years)
        )

    def calculate_interest_earned(self, years: float) -> float:
        """
        Calculate the interest earned over the period.

        Args:
            years: Number of years

        Returns:
            Interest earned (final amount - principal)
        """
        final_amount = self.calculate_final_amount(years)
        return final_amount - self.principal

    def get_breakdown(self, years: float) -> Dict[str, float]:
        """
        Get a detailed breakdown of the investment.

        Args:
            years: Number of years

        Returns:
            Dictionary with principal, final_amount, and interest_earned
        """
        final_amount = self.calculate_final_amount(years)
        interest_earned = final_amount - self.principal

        return {
            "principal": self.principal,
            "final_amount": final_amount,
            "interest_earned": interest_earned,
            "years": years,
            "annual_rate": self.annual_rate * 100,
            "compounds_per_year": self.compounds_per_year
        }

    def get_growth_schedule(self, years: float, intervals: int = None) -> List[Dict]:
        """
        Get a year-by-year growth schedule.

        Args:
            years: Number of years
            intervals: Number of intervals to show (defaults to yearly)

        Returns:
            List of dictionaries with amount at each interval
        """
        if intervals is None:
            intervals = int(years)

        schedule = []
        for i in range(intervals + 1):
            year = (i / intervals) * years
            amount = self.calculate_final_amount(year)
            schedule.append({
                "year": round(year, 2),
                "amount": round(amount, 2),
                "interest_earned": round(amount - self.principal, 2)
            })

        return schedule


class InvestmentComparator:
    """Compare multiple investment scenarios."""

    def __init__(self):
        """Initialize the comparator."""
        self.scenarios: Dict[str, CompoundInterestCalculator] = {}

    def add_scenario(self, name: str, principal: float, annual_rate: float,
                    compounds_per_year: int = 1) -> None:
        """
        Add an investment scenario.

        Args:
            name: Name of the scenario
            principal: Initial investment
            annual_rate: Annual interest rate (as percentage)
            compounds_per_year: Compounding frequency
        """
        self.scenarios[name] = CompoundInterestCalculator(
            principal, annual_rate, compounds_per_year
        )

    def compare(self, years: float) -> Dict[str, Dict]:
        """
        Compare all scenarios after a given period.

        Args:
            years: Number of years to compare

        Returns:
            Dictionary with comparison results for each scenario
        """
        results = {}
        for name, calculator in self.scenarios.items():
            results[name] = calculator.get_breakdown(years)
        return results

    def find_best_scenario(self, years: float) -> Tuple[str, Dict]:
        """
        Find the scenario with the highest final amount.

        Args:
            years: Number of years to compare

        Returns:
            Tuple of (scenario_name, breakdown_dict)
        """
        results = self.compare(years)
        best_name = max(results.keys(),
                       key=lambda x: results[x]["final_amount"])
        return best_name, results[best_name]


def print_breakdown(breakdown: Dict, name: str = "Investment") -> None:
    """
    Pretty print an investment breakdown.

    Args:
        breakdown: Dictionary from get_breakdown()
        name: Name to display
    """
    print(f"\n{'='*50}")
    print(f"{name}")
    print(f"{'='*50}")
    print(f"Principal:           ${breakdown['principal']:,.2f}")
    print(f"Annual Rate:         {breakdown['annual_rate']:.2f}%")
    print(f"Compounds/Year:      {breakdown['compounds_per_year']}")
    print(f"Time Period:         {breakdown['years']} years")
    print(f"{'-'*50}")
    print(f"Final Amount:        ${breakdown['final_amount']:,.2f}")
    print(f"Interest Earned:     ${breakdown['interest_earned']:,.2f}")
    print(f"{'='*50}\n")


def print_comparison(comparison: Dict) -> None:
    """
    Pretty print a comparison of scenarios.

    Args:
        comparison: Dictionary from compare()
    """
    print(f"\n{'='*70}")
    print(f"{'INVESTMENT COMPARISON':^70}")
    print(f"{'='*70}")
    print(f"{'Scenario':<20} {'Principal':>15} {'Final Amount':>15} {'Interest':>15}")
    print(f"{'-'*70}")

    for name, breakdown in comparison.items():
        print(f"{name:<20} ${breakdown['principal']:>14,.2f} "
              f"${breakdown['final_amount']:>14,.2f} "
              f"${breakdown['interest_earned']:>14,.2f}")

    print(f"{'='*70}\n")
