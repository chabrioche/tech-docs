---
template: report
title: Output voltage and supply current of the SB-4 board
subtitle: Production test of lot 12
number: SB4-TR-012
revision: A
date: 2026-12-30
status: Passed
author: Test team
---

**Summary**

The 79 boards of lot 12 were measured at the end of the line. The output voltage of every board is
inside its limits, with a mean of 3.301 V. The supply current of the sample board is under its limit in the
four power modes. The lot passes.

**Conclusion**

- The lot passes the two tests, with no board rejected
- Mean output voltage of 3.301 V, for a nominal value of 3.300 V
- All the boards are between 3.26 V and 3.34 V, inside the limits of 3.20 V and 3.40 V
- The supply current is 24 mA in run mode, for a limit of 30 mA

## Boards under test

The SB-4 board has a regulator that makes 3.3 V from its supply of 5.0 V. Each board of a lot is tested for
this output voltage at the end of the line, before it is packed. The supply current is a design value: it
changes little from board to board, so it is checked on one board per lot.

This report covers lot 12, built in week 52 of 2026. No board of the lot was reworked before the tests.

Table: The lot.

| Item | Value |
| --- | --- |
| Product | SB-4 sensor board |
| Lot | 12 |
| Number of boards | 79 |
| Boards tested for the output voltage | 79 |
| Boards tested for the supply current | 1, taken at random |
| Date of the tests | 2026-12-29 |

## Setup

The bench is the one that tests every lot of the SB-4. A fixture with spring pins holds the board and connects
its supply, its output and its load. The instruments are calibrated once a year, and their last calibration is
from September 2026.

The tests ran on the bench of the end of the line, at 23 °C, with a supply of 5.0 V.

Table: Instruments of the bench.

| Instrument | Use | Accuracy |
| --- | --- | --- |
| Multimeter, 6.5 digits | Output voltage | ±1 mV |
| Source and measure unit | Supply current | ±0.1 mA |
| Thermometer of the bench | Ambient temperature | ±0.5 °C |

## Method

1. The bench switches the board on and waits for 2 s.
2. It measures the output voltage $V_\text{out}$ with a load of 100 mA.
3. On one board of the lot, it measures the supply current $I$ in each power mode, with no load.

A board passes the first test when

$$3.20\ \text{V} \le V_\text{out} \le 3.40\ \text{V}$$

The wait of 2 s lets the regulator and the load settle. The load of 100 mA is the highest current that the
board gives in use, so the measured voltage is the lowest that a user will see. For the supply current, the
bench sets each power mode through the test connector of the board and waits for 1 s before it reads the
current.

## Results

### Output voltage

The 79 values are in classes of 10 mV (figure 1). They are all between 3.26 V and 3.34 V.

![Output voltage of the 79 boards of lot 12, in classes of 10 mV. The dashed line is the mean.](output-voltage.svg)

The values are spread on both sides of the nominal value, with no board far from the others. The shape is
close to a bell, as expected from the tolerance of the two resistors that set the voltage.

### Statistics of the output voltage

The mean of the 79 values is $\mu$ = 3.301 V and their standard deviation is $\sigma$ = 14 mV. With the lower
limit $L$ = 3.20 V and the upper limit $U$ = 3.40 V, the capability of the process is

$$C_\text{pk} = \frac{\min(U - \mu,\ \mu - L)}{3\sigma}$$

Here $C_\text{pk}$ = 0.099 / 0.042 = 2.4. A value above 1.33 is the target of the line.

Table: Statistics of the output voltage.

| Quantity | Value |
| --- | --- |
| Lowest value | 3.26 V |
| Highest value | 3.34 V |
| Mean $\mu$ | 3.301 V |
| Standard deviation $\sigma$ | 14 mV |
| Capability $C_\text{pk}$ | 2.4 |

### Supply current

The supply current of the sample board is under its limit in each mode (figure 2).

![Supply current of the sample board in each power mode.](supply-current.svg)

Table: Results against the limits.

| Test | Measured | Limit | Result |
| --- | --- | --- | --- |
| Output voltage, lowest board | 3.26 V | 3.20 V min | Pass |
| Output voltage, highest board | 3.34 V | 3.40 V max | Pass |
| Supply current, run | 24 mA | 30 mA max | Pass |
| Supply current, idle | 9 mA | 12 mA max | Pass |
| Supply current, sleep | 3 mA | 4 mA max | Pass |
| Supply current, standby | 1 mA | 2 mA max | Pass |

The four currents are in the order that the design expects: each mode switches off more of the board than the
one before. The margin is 20 % or more in each mode.

## Uncertainty

The multimeter is accurate to ±1 mV. The closest board is 60 mV away from a limit, so the uncertainty of the
instrument cannot change a result. The source and measure unit is accurate to ±0.1 mA, and the closest current
is 1 mA under its limit.

## Deviations

None. The tests followed the method of this report, with the instruments of table 2 inside their calibration
dates.

## Limits of this report

The supply current was measured on one board only. The tests ran at 23 °C: this report says nothing about
other temperatures.

The output voltage was measured with one load only. The earlier lots, 9 to 11, gave the same mean within
5 mV, so the process is stable, but this report does not replace the qualification of the board over
temperature and load.

## Approval

Table: Who did what.

| Role | Team | Date |
| --- | --- | --- |
| Tested by | Test team | 2026-12-29 |
| Checked by | Quality team | 2026-12-30 |
| Released by | Production team | 2026-12-30 |
