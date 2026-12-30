---
template: release
title: SB-4 firmware
subtitle: Version 2.4.0
number: SB4-RN-240
revision: 2.4.0
date: 2026-12-30
status: Released
author: Firmware team
contents: yes
---

**Summary**

Version 2.4.0 of the firmware of the SB-4 sensor board is the release for boards that run on a battery. It adds a sleep mode that takes 3 mA, a period of measurement that the host can set, and a start that is more than twice as fast. It also corrects five faults that customers reported on versions 2.2 and 2.3. It works on every SB-4 board from revision B, and the commands of version 2.3 do not change.

**Highlights**

- A sleep mode that takes 3 mA, for 24 mA in run mode
- A period of measurement from 1 s to 3600 s, set by the host
- A start in 0.8 s, for 2.1 s before
- The measurement no longer stops after a short cut of the supply
- An update over the bus, with no cable to plug on the board

## New

This version has four new functions. The first two were asked by the customers who put the board in a product on a battery. The two others make the work of the integrator simpler.

### Sleep mode

The command `SLEEP` puts the board in a mode where only the bus and the clock stay on. The board takes 3 mA in this mode, for 24 mA in run mode and 9 mA in idle mode. A byte on the bus wakes the board in 20 ms, and the first measurement is ready 180 ms later.

With one measurement every minute, a board that sleeps between two measurements takes 3.1 mA on average. A battery of 2600 mAh then lasts about 34 days, for 4 days with version 2.3.

Table: Supply current of the board in each mode, at 5.0 V and 23 °C.

| Mode | Current, typical | Current, maximum | Wake time |
| --- | --- | --- | --- |
| Run | 24 mA | 30 mA | |
| Idle | 9 mA | 12 mA | 2 ms |
| Sleep | 3 mA | 4 mA | 20 ms |

### Period of the measurement

The command `PERIOD` sets the time between two measurements, from 1 s to 3600 s, in steps of 1 s. The default stays 2 s, as in version 2.3. The board keeps the value in its memory, so it comes back after a cut of the supply.

### Update over the bus

The firmware can now be sent over the I2C bus, by the host of the board. The cable W2 and the connector J3 are no longer needed for an update in the field. The update with the cable still works, and stays the way to repair a board whose firmware is damaged.

### Version and serial number

The command `INFO` gives the version of the firmware, the revision of the board and its serial number in one answer of 12 bytes. Before, the host had to read three registers.

## Changed

Three things work in another way than in version 2.3. None of them asks for a change in the software of the host.

- **Start of the board.** The board starts in 0.8 s, for 2.1 s in version 2.3. The self test of the memory now runs after the first measurement, and no longer before it. A fault of the memory is reported at most 3 s after the start.
- **LED.** The LED blinks for 50 ms at each measurement, for 200 ms before. On a board that measures every 2 s, this saves 0.4 mA on average.
- **Filter of the measurement.** The value is the mean of 8 samples, for 4 before. The noise of the value goes from 0.08 °C to 0.05 °C. The time of one measurement goes from 90 ms to 180 ms.

> **Note.** A host that reads the value less than 180 ms after a wake gets the last value before the sleep. The bit `READY` of the status register says when the new value is there.

## Fixed

Five faults are corrected. The column "Since" gives the first version that had the fault.

Table: Faults corrected in version 2.4.0.

| Reference | Fault | Since | Seen by |
| --- | --- | --- | --- |
| SB4-212 | The measurement stopped after a cut of the supply shorter than 100 ms, until the next start | 2.2.0 | Three customers |
| SB4-219 | The value was wrong for 4 s after a change of the period | 2.3.0 | Internal tests |
| SB4-224 | The board did not answer at the address 0x4F | 2.3.0 | One customer |
| SB4-231 | The alert output stayed active after the value came back under the limit | 2.2.0 | Two customers |
| SB4-236 | The status register said "ready" during the self test | 2.3.1 | Internal tests |

### The fault SB4-212 in detail

This fault is the one that customers saw the most. After a cut of the supply shorter than 100 ms, the processor started again but the sensor did not, because its own supply had not gone under its reset level. The firmware then waited for an answer that never came.

The firmware now sends a reset command to the sensor at each start, and starts the measurement again when the sensor does not answer for 500 ms. A test bench cut the supply 10 000 times, with cuts from 5 ms to 500 ms: the measurement came back every time, in less than 1.2 s.

## Known issues

Two faults are known and not corrected in this version. Both have a way around them.

- **First value after a wake.** In sleep mode, the first measurement after a wake is up to 0.2 °C too high, because the sensor warms up when it starts. Read the second measurement, or subtract 0.2 °C. A correction is planned for version 2.5.
- **Update over the bus at 400 kHz.** The update over the bus fails about one time in fifty when the bus runs at 400 kHz with a cable longer than 1 m. The board keeps its old firmware when the update fails. Run the update at 100 kHz.

## Compatibility

### Boards

This version works on the SB-4 boards of revision B and later. A board of revision A has a memory of 32 KB, which is too small: it stays on version 2.3, which keeps its corrections of safety until 2027-12-31.

Table: Versions of the firmware for each revision of the board.

| Revision of the board | Memory | Latest version | Sleep mode |
| --- | --- | --- | --- |
| A | 32 KB | 2.3.4 | No |
| B | 64 KB | 2.4.0 | Yes |
| C | 64 KB | 2.4.0 | Yes |

### Host software

The commands and the registers of version 2.3 do not change. A host written for version 2.3 works with version 2.4.0 with no change. The library `sb4-host` needs its version 1.6 or later to use the commands `SLEEP`, `PERIOD` and `INFO`.

### Settings

The board keeps its address, its limits of alert and its calibration during the update. The period of the measurement is new: it takes its default of 2 s.

## How to update

The update takes about 40 s with the cable, and about 2 minutes over the bus. The board does not measure during the update.

### With the cable

1. Switch the board off, and connect the cable W2 to the connector J3.
2. Switch the board on. The LED stays on: the board waits for the firmware.
3. Run `sb4-update --cable sb4-2.4.0.bin` on the computer.
4. Wait for the LED to blink three times, then switch the board off and take the cable away.

### Over the bus

1. Check that the bus runs at 100 kHz.
2. Run `sb4-update --bus 0x48 sb4-2.4.0.bin` on the host, with the address of the board.
3. Wait for the end of the command. The board starts again on its own.
4. Run `sb4-update --info 0x48` and check that the version is 2.4.0.

> **Caution.** Do not switch the supply off during the update. If the update is cut, the board keeps its old firmware and the update can be run again.

## Files of this release

Table: Files of version 2.4.0.

| File | Size | Use |
| --- | --- | --- |
| `sb4-2.4.0.bin` | 48 KB | The firmware, for the boards of revision B and C |
| `sb4-host-1.6.0.tar.gz` | 112 KB | The library for the host, in C |
| `sb4-update` | 86 KB | The tool for the update, for Linux, macOS and Windows |

## Support

Questions and faults go to the firmware team, with the answer of the command `INFO` and the steps that show the fault. Version 2.3 gets corrections of safety until 2027-12-31. Version 2.2 is no longer maintained.
