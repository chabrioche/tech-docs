---
template: release
title: SB-4 firmware
subtitle: Version 2.4.0
revision: 2.4.0
date: 2026-12-30
status: Released
author: Firmware team
---

**Summary**

Version 2.4.0 of the firmware of the SB-4 board adds a low power mode and makes the start of the board
faster. It corrects three faults of version 2.3. It works on every SB-4 board from revision B.

**Highlights**

- A sleep mode that takes 3 mA, for a board on a battery
- A start in 0.8 s, for 2.1 s before
- The measurement no longer stops after a short cut of the supply

## New

- **Sleep mode.** The command `SLEEP` puts the board in a mode that takes 3 mA. A byte on the bus wakes it
  in 20 ms.
- **Period of the measurement.** The command `PERIOD` sets the time between two measurements, from 1 s to
  3600 s. The default stays 2 s.

## Changed

- The board starts in 0.8 s, for 2.1 s in version 2.3: the self test of the memory runs after the first
  measurement, and no longer before it.
- The LED blinks for 50 ms at each measurement, for 200 ms before, to save current.

## Fixed

Table: Faults corrected in this version.

| Reference | Fault | Since |
| --- | --- | --- |
| SB4-212 | The measurement stopped after a cut of the supply shorter than 100 ms | 2.2.0 |
| SB4-219 | The value was wrong for 4 s after a change of the period | 2.3.0 |
| SB4-224 | The board did not answer at the address 0x4F | 2.3.0 |

## Known issues

- In sleep mode, the first measurement after a wake is 0.2 °C too high. Read the second one.

## Compatibility

This version works on the boards of revision B and later. A board of revision A stays on version 2.3.
The commands of version 2.3 do not change.

## How to update

1. Connect the board to the computer with the cable W2.
2. Run `sb4-update sb4-2.4.0.bin`.
3. Wait for the green LED to blink three times, then switch the board off and on.

> **Caution.** Do not switch the supply off during the update, which takes about 40 s.
