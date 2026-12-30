---
template: design
title: Sleep mode of the SB-4 firmware
number: SB4-DD-007
revision: 1.1
date: 2026-12-30
status: Approved
author: Firmware team
---

**Context**

Customers put the SB-4 board in products on a battery. Between two measurements the board waits in idle mode
and takes 9 mA, so a battery of 2000 mAh lasts 9 days. This document describes a sleep mode for version
2.4.0 of the firmware: what it does, why this way and not another, and what it costs.

**Goals**

- An average current under 3.5 mA with one measurement per minute
- A wake in less than 50 ms, by the host
- No new wire between the host and the board
- Not a goal: a lower current in run mode

**Revision history**

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-10-20 | First issue |
| 1.1 | 2026-12-30 | Wake time measured on three boards |

## Requirements

Table: Requirements of the specification SB4-SP-002 that this design covers.

| Requirement | Text | Covered in |
| --- | --- | --- |
| REQ-15 | The board takes 4 mA at most in sleep mode, and wakes in 20 ms | Sections 2 and 4 |
| REQ-16 | The host sets the period of the measurement from 1 s to 3600 s | Section 2 |

## Architecture

The firmware has three power modes. The command `SLEEP` of the host puts the board in sleep mode. A byte on
the bus wakes it, and the timer of the period wakes it for each measurement.

Table: Power modes of the board.

| Mode | What runs | Current | Leaves the mode on |
| --- | --- | --- | --- |
| Run | Everything | 24 mA | The end of the measurement |
| Idle | The clocks and the bus | 9 mA | The timer, or the command `SLEEP` |
| Sleep | The bus receiver and a slow timer | 3 mA | A byte on the bus, or the timer |

### States

The power modes are the states of one machine, in the file `power.c`. The other parts of the firmware do not
change the mode: they ask the machine with `power_request()`.

Table: Transitions of the power machine.

| From | Event | To | What the firmware does |
| --- | --- | --- | --- |
| Idle | Command `SLEEP` | Sleep | Stops the main clock, keeps the bus receiver on |
| Sleep | Timer of the period | Run | Starts the main clock, then a measurement |
| Sleep | Byte on the bus | Idle | Starts the main clock, then reads the command |
| Run | End of the measurement | Sleep or Idle | Goes back to the mode before the measurement |
| Idle | 100 ms with no valid command, after a wake | Sleep | Stops the main clock again |

### Wake by the bus

The first byte from the host wakes the board, but the board loses it: the main clock takes 20 ms to start.
The host sends one byte, waits for 20 ms, then sends its command. This is the only change for the host.

## Alternatives

Table: Options that were compared.

| Option | Current | Wake time | New wire | Decision |
| --- | --- | --- | --- | --- |
| Stay in idle mode | 9 mA | 1 ms | No | Refused: far above the goal |
| Sleep, with the bus receiver on | 3 mA | 20 ms | No | Chosen |
| Standby, with everything off | 1 mA | 800 ms | Yes | Refused: a new wire, and a slow wake |

Standby takes less current, but only a pin can wake the board: every host would need a new wire and a new
board. The sleep mode reaches the goal with the cable that the customers have.

## Current budget

A measurement takes $t_\text{run}$ = 50 ms in run mode. With a period $T$, the average current is

$$I_\text{avg} = \frac{I_\text{run}\,t_\text{run} + I_\text{sleep}\,(T - t_\text{run})}{T}$$

Table: Average current from equation (1), and the life of a battery of 2000 mAh.

| Period $T$ | $I_\text{avg}$ | Life of the battery |
| --- | --- | --- |
| 2 s | 3.5 mA | 23 days |
| 60 s | 3.0 mA | 27 days |
| 3600 s | 3.0 mA | 27 days |

## Memory

The sleep mode adds one file and two commands. It fits in the application region of the flash memory.

Table: Flash memory of the application, in KB.

| Part | Version 2.3 | Version 2.4 |
| --- | --- | --- |
| Application | 96.2 | 98.9 |
| Free | 31.8 | 29.1 |
| Region | 128.0 | 128.0 |

## Tests

The machine of the power modes has no access to the hardware: its tests run on a computer, with one test
per row of table 3. The current and the wake time are measured on three boards, in the test case TC-02 of
the qualification plan SB4-TP-024.

## Risks

Table: Risks of this design.

| Risk | What can happen | What we do |
| --- | --- | --- |
| R-01 | Noise on the bus wakes the board too often | Go back to sleep after 100 ms with no valid command |
| R-02 | The first measurement after a wake is wrong | Measured: 0.2 °C too high. Written in the release note |

## Open questions

- Does the host need to know why the board woke? Nobody asked for it yet.
