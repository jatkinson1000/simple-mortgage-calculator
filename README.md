# Simple Mortgage Calculator

![GitHub](https://img.shields.io/github/license/jatkinson1000/simple-mortgage-calculator)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

A small, simple Python module for those who want to explore different
mortgage parameters to evaluate and understand, with access to the
intermediate data.

See the associated post on my website here:
[jackatkinson.net/post/mortgage-calculator](https://jackatkinson.net/post/mortgage-calculator)


## Usage

Usage is allowed under the [licensing specified](https://github.com/jatkinson1000/simple-mortgage-calculator#license).
Usage and contributions are welcomed.


### Installation

To install the library clone this repository and navigate into it.

The `mortgage` package can then be installed into the Python environment by running:

    pip install ./

This will also install `numpy` as a dependency.

It is recommended to do this from within a virtual environment.


### Getting Started

The code provides a single basic class `Mortgage` with a main method
`run_estimate()`.
These can be used directly through the Python repl.
For example, for a loan of 10,000.00 and arrangment fee of 999.00 at an
interest rate of 4.5% (fixed for 3 years) over a term of 10 years we can run:
```python
import mortgage

my_mortgage = mortgage.Mortgage(
    loan=10000.00,
    fee=999.00,
    rate=4.5,
    fixed_term=3,
    full_term=10,
)

my_mortgage.run_estimate()

```
which will generate the following output:
```
================================================================================
Analysis for loan=10000.00, fee=999.00, interest rate=4.50%, term=10y:
================================================================================

===================================
Monthly repayments are: 113.99
===================================

=========================
Short form output:
=========================
Start of Loan:  balance = 10999.00,     repaid = 0.00,  interest = 0.00
After year 1:   balance = 10107.84,     repaid = 1367.88,       interest = 476.72
After year 2:   balance = 9175.75,      repaid = 1367.88,       interest = 435.79
After year 3:   balance = 8200.83,      repaid = 1367.88,       interest = 392.96
==== End of fixed-term ====
After year 4:   balance = 7181.11,      repaid = 1367.88,       interest = 348.16
After year 5:   balance = 6114.56,      repaid = 1367.88,       interest = 301.33
After year 6:   balance = 4999.02,      repaid = 1367.88,       interest = 252.34
After year 7:   balance = 3832.22,      repaid = 1367.88,       interest = 201.08
After year 8:   balance = 2611.83,      repaid = 1367.88,       interest = 147.49
After year 9:   balance = 1335.36,      repaid = 1367.88,       interest = 91.41
After year 10:  balance = 0.25,         repaid = 1367.88,       interest = 32.77
```

### Further options

Additional options to the `Mortgage` class are:

- `month_start`\
  int, default `1`.
  Starting calendar month of the mortgage for calculating daily interest (default is 1).

- `overpay`\
  Float, default `0.00`.
  A monthly overpayment that is added to the base calculation of monthly repayment and
  used in all calculations/reports.

Options to the `run_estimate()` method are:

- `print_long`\
  Bool, default `False`.
  If set to `True` a longer output will be printed with the sums to date:
  ```
  ...
  ========================
  End of Year 6:
          Interest: 2317.02
          Repaid: 12560.88
          Balance: 45902.34

          Total Interest: 24609.44
          Repaid: 125608.80
  ========================
  ...
  ```
- `monthly_output`\
  Bool, default `False`.
  If set to `True` interest and balance will be written at monthly intervals:
  ```
  ...
  Month 10 interest: 181.90
  Month 10 balance:  47641.76
  Month 11 interest: 178.66
  Month 11 balance:  46773.68
  Month 12 interest: 175.40
  Month 12 balance:  45902.34
  After year 6:   balance = 45902.34,     repaid = 12560.88,      interest = 2317.02
  ...
  ```
- `daily_interest`\
  Bool, default `False`.
  If `True` calculate interest at a daily interval instead of monthly.
  If the loan begins in a month other than January then this should be
  specified when constructing the `Mortgage` through the `month_start`
  argument, e.g. for April:
  ```python
  my_mortgage = mortgage.Mortgage(..., month_start=4)
  ```

For full details see the source code and associated docstrings.


## License

Copyright &copy; Jack Atkinson

This code is distributed under the
[GNU GPL v3](https://github.com/jatkinson1000/simple-mortgage-calculator/blob/main/LICENSE) license.


## Contributions

Contributions are welcome.

For feature requests or bugs please open an
[issue](https://github.com/jatkinson1000/simple-mortgage-calculator/issues),
or if you have an addition to make to the code open a 
[pull request](https://github.com/jatkinson1000/simple-mortgage-calculator/pulls).

Any contributions are expected to treat other people with respect and more
generally to follow the guidelines articulated in the
[Python Community Code of Conduct](https://www.python.org/psf/codeofconduct/).
