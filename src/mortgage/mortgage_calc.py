"""Module with a simple Mortgage class."""

import numpy as np

# Days in each month (non-leap year)
MONTH_DAYS: list[int] = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


class Mortgage:
    """Represents a mortgage with typical parameters for loan estimation."""

    def __init__(
        self,
        loan: float,
        fee: float,
        rate: float,
        fixed_term: int,
        full_term: int,
        month_start: int = 1,
        overpay: float = 0,
    ) -> None:
        """
        Initialise the mortgage object.

        Parameters
        ----------
        loan : float
            The principal loan amount.
        fee : float
            Arrangement fees to be added to the loan.
        rate : float
            Annual interest rate as a percentage (e.g. 4.5 for 4.5%).
        fixed_term : int
            Fixed-term interest period in years.
        full_term : int
            Total loan duration in years.
        month_start : int
            Starting calendar month for calculating daily interest (default is 1).
        overpay : float
            Monthly overpayment amount. Added to the calculated base repayment.
        """
        self.loan: float = loan
        self.fee: float = fee
        self.rate: float = rate
        self.fixed_term: int = fixed_term
        self.full_term: int = full_term
        self.month_start: int = month_start
        self.overpay: float = overpay

        self.interest: np.ndarray = np.zeros(self.full_term + 1)
        self.balance: np.ndarray = np.zeros(self.full_term + 1)
        self.repaid: np.ndarray = np.zeros(self.full_term + 1)

        self.total_loan: float = self.loan + self.fee
        self.balance[0] = self.total_loan
        self.monthly_rate: float = self.rate / (100 * 12)
        self.daily_rate: float = self.rate / (100 * sum(MONTH_DAYS))
        self.full_term_months: int = self.full_term * 12

        self.monthly_repayment: float = (
            self.calculate_monthly_repayment() + self.overpay
        )

    def calculate_monthly_repayment(self) -> float:
        """
        Calculate monthly repayments using the 'Annuity equation'.

        This does not take into account any overpayments and is based solely on the
        interest rate, term, and loan size.

        Returns
        -------
        monthly_repayment : float
            The amount to be repaid each month based on parameters.
        """
        monthly_repayment = np.round(
            self.total_loan
            * self.monthly_rate
            * (1 + self.monthly_rate) ** self.full_term_months
            / ((1 + self.monthly_rate) ** self.full_term_months - 1),
            decimals=2,
        )

        return monthly_repayment

    def monthly_interest(
        self, balance: float, month_idx: int, daily_interest: bool
    ) -> float:
        """
        Calculate the interest for a given month.

        Parameters
        ----------
        balance : float
            The current loan balance.
        month_idx : int
            The index of the current month (0-11).
        daily_interest : bool
            Whether to calculate interest daily or monthly.
        daily_rate : float
            The daily interest rate.
        monthly_rate : float
            The monthly interest rate.

        Returns
        -------
        float
            The calculated interest for the month.
        """
        if daily_interest:
            return np.round(
                balance * self.daily_rate * MONTH_DAYS[month_idx], decimals=2
            )
        return np.round(balance * self.monthly_rate, decimals=2)

    def print_yearly_summary(
        self,
        year: int,
        interest_ann: float,
        repaid_ann: float,
        balance_ann: float,
        print_long: bool,
    ) -> None:
        """
        Print a yearly summary of the mortgage details.

        Parameters
        ----------
        year : int
            The current year of the mortgage calculation (0-indexed).
        interest_ann : float
            The annual interest for the current year.
        repaid_ann : float
            The amount repaid during the current year.
        balance_ann : float
            The remaining balance at the end of the current year.
        print_long : bool
            Whether to print the detailed (long) summary or a concise one.

        Returns
        -------
        None
        """
        if print_long:
            print("========================")
            print(f"End of Year {year + 1}:")
            print(f"\tInterest: {interest_ann:.2f}")
            print(f"\tRepaid: {repaid_ann:.2f}")
            print(f"\tBalance: {balance_ann:.2f}")
            print("")
            print(f"\tTotal Interest: {sum(self.interest):.2f}")
            print(f"\tRepaid: {sum(self.repaid):.2f}")
            print("========================")
            print("")
        else:
            print(
                f"After year {year + 1}:"
                f"\tbalance = {self.balance[year + 1]:.2f},"
                f"\trepaid = {self.repaid[year + 1]:.2f},"
                f"\tinterest = {self.interest[year + 1]:.2f}"
            )

    def run_estimate(
        self,
        daily_interest: bool = False,
        monthly_output: bool = False,
        print_long: bool = False,
    ) -> None:
        """
        Run an estimate of the loan period.

        Parameters
        ----------
        daily_interest : bool, optional
            Calculate interest daily if True, otherwise monthly. Defaults is False.
        monthly_output : bool, optional
            Print a summary for each month if True. Default is False.
        print_long : bool
            Print long-form output if True, otherwise 1-line-per-year. Default is False.

        Returns
        -------
        None
        """
        # Output Header
        print(f"{'=' * 80}")
        print(
            f"Analysis for loan={self.loan:.2f}, "
            f"fee={self.fee:.2f}, "
            f"interest rate={self.rate / 100:.2%}, "
            f"term={self.full_term}y:"
        )
        print(f"{'=' * 80}")
        print("")

        print(f"{'=' * 35}")
        print(f"Monthly repayments are: {self.monthly_repayment:.2f}")
        print(f"{'=' * 35}")
        print("")

        if print_long:
            print(f"{'=' * 25}")
            print("Long form output:")
            print(f"{'=' * 25}")
            print("")
            print("Start of loan:")
            print(f"\tInterest: {self.interest[0]}")
            print(f"\tRepaid: {self.repaid[0]}")
            print(f"\tBalance: {self.balance[0]}")
            print("========================")
            print("")
        else:
            print(f"{'=' * 25}")
            print("Short form output:")
            print(f"{'=' * 25}")
            print(
                f"Start of Loan:"
                f"\tbalance = {self.balance[0]:.2f},"
                f"\trepaid = {self.repaid[0]:.2f},"
                f"\tinterest = {self.interest[0]:.2f}"
            )

        # Main loop over all months and years of loan calculating values
        for year in range(self.full_term):
            # Initialise values for this year
            interest_ann: float = 0.0
            repaid_ann: float = 0.0
            balance_ann: float = self.balance[year]

            for month in range(12):
                month_idx: int = (self.month_start + month) % 12
                interest_mon: float = self.monthly_interest(
                    balance_ann,
                    month_idx,
                    daily_interest,
                )
                interest_ann += interest_mon
                repaid_ann += self.monthly_repayment
                balance_ann += interest_mon - self.monthly_repayment

                if monthly_output:
                    print(f"Month {month + 1} interest: {interest_mon:.2f}")
                    print(f"Month {month + 1} balance:  {balance_ann:.2f}")

            # Store end of year values in arrays
            self.interest[year + 1] = interest_ann
            self.repaid[year + 1] = repaid_ann
            self.balance[year + 1] = balance_ann

            # Write annual output to screen
            self.print_yearly_summary(
                year, interest_ann, repaid_ann, balance_ann, print_long
            )
            if year + 1 == self.fixed_term:
                print("==== End of fixed-term ====")
