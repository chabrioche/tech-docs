---
template: plan
title: Qualification of the SB-4 firmware
subtitle: Version 2.4.0
number: SB4-TP-024
revision: A
date: 2026-12-30
status: Approved
author: Test team
---

**Purpose**

This plan says how to qualify version 2.4.0 of the firmware of the SB-4 board before its release. It covers
the three requirements that this version changes: the start time, the current in sleep mode and the short
cut of the supply. It also checks the period of the measurement and the update from version 2.3. The tester prints it, follows each test case and writes each result in it.

**Pass criteria**

- Every test case passes on the three boards
- A step with no measured value does not pass
- One failed step stops the qualification until the fault is corrected

## Items under test

Table: What is tested.

| Item | Identification |
| --- | --- |
| Board | Three SB-4 boards of revision B, from lot 12 |
| Firmware | Version 2.4.0, file `sb4-2.4.0.bin` |

## Equipment

Table: Instruments of the bench.

| Instrument | Use | Accuracy |
| --- | --- | --- |
| Source and measure unit | Supply of 5.0 V and supply current | ±0.1 mA |
| Oscilloscope, 100 MHz | Times on the supply and on the bus | ±1 ms |
| Bus adapter and computer | Commands to the board | No value is read from it |

## Conditions

The tests run at 23 °C ± 3 °C, with a supply of 5.0 V and the cable W1. Before each test case, switch the
supply off for 10 s.

## Test cases

Run the test cases in their order, on each of the three boards. Write the serial number of the board at the
top of each copy of this plan. A value is written with its unit, as the instrument shows it.

### TC-01 Start time

Covers REQ-12.

Table: Steps of TC-01.

| Step | Action | Expected | Measured | Result |
| --- | --- | --- | --- | --- |
| 1 | Switch the supply on | The green LED comes on | | |
| 2 | Measure the time from the supply to the first measurement on the bus | 1.0 s at most | | |

### TC-02 Current in sleep mode

Covers REQ-15.

Table: Steps of TC-02.

| Step | Action | Expected | Measured | Result |
| --- | --- | --- | --- | --- |
| 1 | Send the command `SLEEP` | The LED goes off | | |
| 2 | Wait for 5 s, then measure the supply current | 4 mA at most | | |
| 3 | Send one byte on the bus, and measure the time to the answer | 20 ms at most | | |

### TC-03 Short cut of the supply

Covers REQ-21.

Table: Steps of TC-03.

| Step | Action | Expected | Measured | Result |
| --- | --- | --- | --- | --- |
| 1 | Cut the supply for 50 ms, ten times, with 5 s between two cuts | The LED stays on | | |
| 2 | Count the measurements on the bus for 60 s | 28 at least | | |

### TC-04 Period of the measurement

Covers REQ-16.

Table: Steps of TC-04.

| Step | Action | Expected | Measured | Result |
| --- | --- | --- | --- | --- |
| 1 | Send the command `PERIOD 10` | The board answers `OK` | | |
| 2 | Measure the time between two measurements on the bus | 10.0 s ± 0.1 s | | |
| 3 | Switch the supply off for 10 s, then on, and measure the time again | 10.0 s ± 0.1 s | | |
| 4 | Send the command `PERIOD 0` | The board answers `ERROR` | | |

### TC-05 Update from version 2.3

Covers REQ-30.

Table: Steps of TC-05.

| Step | Action | Expected | Measured | Result |
| --- | --- | --- | --- | --- |
| 1 | Write firmware 2.3.1 in the board, and send `PERIOD 10` | The board answers `OK` | | |
| 2 | Run `sb4-update sb4-2.4.0.bin` | The green LED blinks three times | | |
| 3 | Switch the board off and on, and read the version | 2.4.0 | | |
| 4 | Measure the time between two measurements on the bus | 10.0 s ± 0.1 s | | |

## Traceability

Table: Requirements and the test cases that cover them.

| Requirement | Text | Test case |
| --- | --- | --- |
| REQ-12 | The board gives its first measurement less than 1.0 s after the supply comes | TC-01 |
| REQ-15 | The board takes 4 mA at most in sleep mode, and wakes in 20 ms | TC-02 |
| REQ-21 | The measurement goes on after a cut of the supply shorter than 100 ms | TC-03 |
| REQ-16 | The host sets the period of the measurement from 1 s to 3600 s, and the board keeps it | TC-04 |
| REQ-30 | An update keeps the settings of the board | TC-05 |

## Sign-off

Table: Who ran the tests, and who accepts the result.

| Role | Name | Date | Signature |
| --- | --- | --- | --- |
| Tester | | | |
| Test lead | | | |
