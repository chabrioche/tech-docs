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

![Output voltage of the 79 boards of lot 12, in classes of 10 mV. The dashed line is the mean.](example-report-output-voltage.svg)

### Supply current

The supply current of the sample board is under its limit in each mode (figure 2).

![Supply current of the sample board in each power mode.](example-report-supply-current.svg)

Table: Results against the limits.

| Test | Measured | Limit | Result |
| --- | --- | --- | --- |
| Output voltage, lowest board | 3.26 V | 3.20 V min | Pass |
| Output voltage, highest board | 3.34 V | 3.40 V max | Pass |
| Supply current, run | 24 mA | 30 mA max | Pass |
| Supply current, idle | 9 mA | 12 mA max | Pass |
| Supply current, sleep | 3 mA | 4 mA max | Pass |
| Supply current, standby | 1 mA | 2 mA max | Pass |

## Limits of this report

The supply current was measured on one board only. The tests ran at 23 °C: this report says nothing about
other temperatures.
