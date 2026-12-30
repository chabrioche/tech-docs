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

## Results

### Output voltage

The 79 values are in classes of 10 mV (figure 1). They are all between 3.26 V and 3.34 V.

![Output voltage of the 79 boards of lot 12, in classes of 10 mV. The dashed line is the mean.](output-voltage.svg)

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

## Approval

Table: Who did what.

| Role | Team | Date |
| --- | --- | --- |
| Tested by | Test team | 2026-12-29 |
| Checked by | Quality team | 2026-12-30 |
| Released by | Production team | 2026-12-30 |
