---
template: interface
title: Link between the greenhouse controller and the supervisor
number: GH-ICD-003
revision: 1.1
date: 2026-12-30
status: Approved
author: System team
---

**Purpose**

This document fixes the link between the controller of the roof window and the supervisor of the greenhouse:
the cable, the settings of the line, the registers, the times and the errors. The two teams build from this
document only. A change of the link is first a change of this document, agreed by both.

**Parties**

- **Controller.** The board that moves the window. Modbus server. Owner: firmware team.
- **Supervisor.** The computer of the greenhouse. Modbus client. Owner: software team.

**Revision history**

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-10-08 | First issue |
| 1.1 | 2026-12-30 | Registers HR-01 and HR-02 for the two limits |

## Physical link

The link is one RS-485 pair with a ground wire, 100 m long at most. Each end has a resistor of 120 Ω between
A and B.

Table: Connector of the link, the same at both ends. A terminal block with three screws.

| Pin | Signal | Wire | Use |
| --- | --- | --- | --- |
| 1 | A | White | Line, not inverted |
| 2 | B | Blue | Line, inverted |
| 3 | GND | Black | Reference of the two ends |

## Line settings

Table: Settings of the line. The two ends use the same values.

| Setting | Value |
| --- | --- |
| Protocol | Modbus RTU |
| Speed | 19 200 baud |
| Frame | 8 data bits, even parity, 1 stop bit |
| Address of the controller | 17, from 1 to 247 |
| Functions used | 03, 04 and 06 |

## Frames

A frame is a Modbus RTU frame: the address of the controller, the function, the data, then a CRC of 16
bits with its low byte first. Two frames are 3.5 characters apart at least, 2 ms at 19 200 baud.

The supervisor reads the temperature, register IR-01, and the controller answers 280, which is 28.0 °C:

```
Request   11 04 00 00 00 01 33 5A
Answer    11 04 02 01 18 79 69
```

The supervisor writes 27.5 °C in the open limit, register HR-01. The controller answers with the same frame:

```
Request   11 06 00 00 01 13 CB 07
Answer    11 06 00 00 01 13 CB 07
```

## Registers

A temperature is a signed word of 16 bits, in steps of 0.1 °C: the value 280 is 28.0 °C.

Table: Registers of the controller. R is read by the supervisor, W is written by the supervisor.

| Register | Kind | Address | Name | Access | Range | Default |
| --- | --- | --- | --- | --- | --- | --- |
| IR-01 | Input | 0 | Temperature of the greenhouse | R | −400 to 850 | |
| HR-01 | Holding | 0 | Open limit | R and W | 100 to 400 | 280 |
| HR-02 | Holding | 1 | Close limit | R and W | 50 to 350 | 240 |

The controller refuses a write that leaves HR-01 less than 1.0 °C above HR-02.

The controller keeps HR-01 and HR-02 in its flash memory: they stay after a cut of the supply and after an
update of the firmware. A write takes effect at the next measurement, 2 s later at most.

## Timing

Table: Times of the link.

| Time | Value | Who keeps it |
| --- | --- | --- |
| Answer of the controller | 100 ms at most | Controller |
| Wait before a new try | 1 s | Supervisor |
| Tries before an alarm | 3 | Supervisor |
| Time between two requests | 1 s at least | Supervisor |

## Errors

Table: Exception codes that the controller sends.

| Code | Meaning | When |
| --- | --- | --- |
| 01 | Illegal function | A function other than 03, 04 and 06 |
| 02 | Illegal address | A register that table 3 does not list |
| 03 | Illegal value | A limit out of its range, or HR-01 too close to HR-02 |

A refused write of HR-01 gives the function 06 with its high bit set, then the code:

```
Answer    11 86 03 03 A4
```

After three tries with no answer, the supervisor shows the alarm "Controller lost" and keeps asking every 10 s.

## Open points

Table: Points that this revision leaves open.

| Point | Question | Owner | Due |
| --- | --- | --- | --- |
| OP-01 | Does the supervisor need the state of the window as a register? | Software team | 2027-01-15 |
| OP-02 | Is 19 200 baud enough for an update over the link? | Firmware team | 2027-02-01 |
