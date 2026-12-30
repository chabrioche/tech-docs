---
template: incident
title: The measurement stops after a short cut of the supply
subtitle: SB-4 boards with firmware 2.2 and 2.3
number: SB4-IR-007
date: 2026-12-30
status: Closed
author: Quality team
contents: yes
---

**Summary**

On 2026-11-03, a customer reported that 14 SB-4 boards of one site gave no measurement after a storm. A cut
of the supply shorter than 100 ms left the firmware waiting for the sensor for ever. Switching a board off
and on brought it back. Firmware 2.4.0 corrects the fault, and a test now cuts the supply on every release.

**Impact**

- 14 boards of 60 on one site gave no measurement for 31 hours
- No board was damaged, and no wrong value was sent
- Every board with firmware 2.2 or 2.3 can stop in the same way

## Timeline

Table: What happened, in local time.

| Date and time | Event |
| --- | --- |
| 2026-11-02 21:40 | A storm cuts the supply of the site several times |
| 2026-11-03 08:15 | The customer sees 14 boards with no measurement, and reports it |
| 2026-11-03 11:00 | Support asks the customer to switch one board off and on: it measures again |
| 2026-11-04 04:30 | The customer has switched all the boards off and on. End of the incident |
| 2026-11-10 | The fault is made again on a bench, with a cut of 60 ms |
| 2026-12-30 | Firmware 2.4.0 is released with the correction |

## Detection

The customer found the fault, more than 10 hours after it started. The boards kept answering on the bus, so the alarm
"board lost" of the customer did not go off. Nothing on our side watches the age of a measurement.

## Root cause

1. The boards gave no measurement, because the firmware waited for an answer of the sensor.
2. The sensor did not answer, because the cut had reset it in the middle of a conversion.
3. The firmware waited for ever, because the wait for the sensor had no time limit.
4. The board did not restart, because a cut shorter than 100 ms does not reset the microcontroller.
5. No test found it, because no test cut the supply for less than 1 s.

The root cause is the wait with no time limit, added in version 2.2.0. The missing test is why it reached a
customer.

The trace of the bench shows the fault. The cut of 60 ms takes the supply of the sensor under 1.2 V, and the
sensor resets. The microcontroller has a capacitor of its own and keeps running. It has asked for a
conversion and waits for the "ready" line of the sensor, which never comes.

## Correction

The customer switched the boards off and on: this is the work-around for versions 2.2 and 2.3. In firmware
2.4.0, the wait for the sensor stops after 50 ms, then the firmware resets the sensor and measures again.

## What went well and what did not

- Support found the work-around in less than 3 hours.
- The fault was made again on a bench in one week, from the log of the storm that the customer sent.
- The customer found the fault, not us. The boards had no way to say that they did not measure.
- The change that brought the fault was reviewed, but the review had no question on time limits.

## Actions

Table: Actions, with one owner and one date each.

| Action | What | Owner | Due | Status |
| --- | --- | --- | --- | --- |
| A-01 | Give a time limit to the wait for the sensor | Firmware team | 2026-11-20 | Done |
| A-02 | Add a test that cuts the supply for 50 ms to the qualification | Test team | 2026-12-05 | Done |
| A-03 | Look for other waits with no time limit in the firmware | Firmware team | 2027-01-15 | Open |
| A-04 | Tell the customers of versions 2.2 and 2.3 to update | Support | 2027-01-08 | Open |

Action A-02 is the test case TC-03 of the qualification plan SB4-TP-024. Action A-03 covers the bus, the
flash memory and the sensor: the three parts outside the microcontroller.

## Lessons

- A wait for a part outside the microcontroller always has a time limit.
- A board that answers is not a board that measures: the bus must give the age of the measurement.
