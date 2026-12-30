---
template: spec
title: A thermostat with hysteresis for a greenhouse roof window
number: GH-FW-012
revision: 1.2
date: 2026-11-12
status: Approved
author: Firmware team
name: Boreal Labs
type: Design file
cover: centered
color: #0f766e
font_title: ../../tramontane/SpaceGrotesk.ttf
text_size: 10.5
margin: 24
justify: no
numbering: no
contents: yes
tables: lines
watermark: Draft
confidentiality: For review
header_left: {name}
header_right: {number} · {status}
footer_left: {title}
footer_right: {page} / {pages}
---

**Purpose**

The controller opens the roof window of a greenhouse above an open limit and closes it under a
close limit. The gap of 4 K between the two limits is a hysteresis: it keeps the motor at rest while the
temperature moves by less than this gap. This document gives the structure of the firmware, its memory map,
the state machine of the window with its transition table, and the Modbus registers of the supervisor.

**Key points**

- Opens the roof window above 28 °C, closes it under 24 °C
- Hysteresis of 4 K: the noise of the probe cannot move the motor
- Moore machine with four states and two limit switches
- Modbus server on RS-485: one input register, two holding registers
- 256 KB of flash memory: bootloader, application, settings
- The settings stay after an update
- Tests of the state machine run on a computer

**Revision history**

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-09-03 | First issue |
| 1.1 | 2026-10-08 | Settings region in the flash memory |
| 1.2 | 2026-11-12 | Modbus holding registers for the two limits |

## Principle

Let $T$ be the temperature in the greenhouse, $T_\text{open}$ the open limit and $T_\text{close}$ the close
limit. The window opens when $T > T_\text{open}$ and closes when $T < T_\text{close}$. Between the two limits it
stays as it is. The width of this band is

$$\Delta T = T_\text{open} - T_\text{close}$$

With the limits of the factory, $T_\text{open}$ = 28 °C and $T_\text{close}$ = 24 °C, so $\Delta T$ = 4 K. The
probe has a noise under 0.1 K, far under $\Delta T$: the noise alone cannot move the window.

A controller with one limit only would open the window just above this limit and close it just under. On a
day when the temperature stays near the limit, the motor would start many times per hour. The two limits
prevent this: after the window opens, the temperature must fall by 4 K before it closes again. In a greenhouse
of this size, such a change takes more than ten minutes, so the motor starts a few times per day at most.

The two limits are settings. The grower changes them from the supervisor for each crop and each season, and
the controller keeps them when its supply is off.

## Structure

The firmware has four layers (figure 1). The application holds the rules of the greenhouse and nothing about
the hardware. The services give it a clock, the settings and the Modbus server. The drivers are the only code
that reads or writes a register of the microcontroller. This cut has one goal: the application and the
services compile on a computer, where the tests replace the drivers with doubles.

The files follow the layers (figure 2). One file holds one part, and its header says what the other parts can
call. The state machine of the window is alone in `src/window.c`, with no call to a driver: it takes the
temperature and the two switches as arguments and returns the command of the motor.

![The layers of the firmware. Each layer uses only the layers under it. White parts are our code, gray parts are libraries, and the light gray part is the hardware.](layers.svg)

![The files of the project. A folder is in bold. The text at the right says what a line holds.](files.svg)

## Flash memory

The microcontroller has 256 KB of flash memory from 0x0800 0000 (figure 3). The three regions fill it:
16 + 224 + 16 = 256 KB.

![The flash memory. The highest address is at the top, and the heights are not to scale.](flash-map.svg)

Table: Regions of the flash memory. The size of a region is the next start address less its own.

| Region | Start | End | Size | Content |
| --- | --- | --- | --- | --- |
| Bootloader | 0x0800 0000 | 0x0800 3FFF | 16 KB | Starts or updates the application. Never changes. |
| Application | 0x0800 4000 | 0x0803 BFFF | 224 KB | The firmware. An update writes this region only. |
| Settings | 0x0803 C000 | 0x0803 FFFF | 16 KB | The two limits and the Modbus address. They stay after an update. |

The bootloader starts first. It checks the checksum of the application, then jumps to it. If the checksum is
wrong, or if the supervisor asks for an update, the bootloader stays active and waits for a new application on
the RS-485 line. It never writes its own region or the settings, so a failed update cannot lose the limits of
the grower: the controller starts again with the old settings and waits for a good application.

The settings region holds two copies of the settings, each with a checksum. A write changes one copy, checks
it, then changes the other. If the supply fails in a write, one good copy is left.

## The window controller

The controller is a Moore machine with four states (figure 4): its output, the command of the motor, depends
on the state alone. Its inputs are $T$ and the two limit switches `top` and `bottom`.

![The states of the window controller, in `src/window.c`, with the limits of the factory. A state stays as it is while its condition is false.](window-states.svg)

Table: Transition table of the window controller.

| State | Motor | Window | Condition to leave | Next state |
| --- | --- | --- | --- | --- |
| WAIT | Off | Closed | $T > T_\text{open}$ | OPEN |
| OPEN | Up | Moves | `top` = 1 | HOLD |
| HOLD | Off | Open | $T < T_\text{close}$ | CLOSE |
| CLOSE | Down | Moves | `bottom` = 1 | WAIT |

Each state has one condition and one next state, so the machine is deterministic. The four states form one
cycle: a full cycle needs $T$ to go above $T_\text{open}$, then under $T_\text{close}$, a change of at least
$\Delta T$.

At the start the controller does not know where the window is. It reads the two switches: with `bottom` = 1 it
starts in WAIT, with `top` = 1 it starts in HOLD, and with neither it starts in CLOSE, which brings the window
to a known place. The motor is never on in two states that follow each other, so the firmware needs no delay
between a move up and a move down.

## Modbus

The supervisor is a computer in the office of the grower. It shows the temperature of each greenhouse and lets
the grower change the limits without going to the controller. The line runs at 19 200 bits per second, with
8 data bits, even parity and 1 stop bit. Each controller has its own address, from 1 to 247, kept in the
settings.

The supervisor is the client, and the controller is the server, on an RS-485 line. A register $r$ holds a
temperature as a whole number of tenths of a degree:

$$T = \frac{r}{10}\ \text{°C}$$

Table: Modbus registers.

| Type | Number | Access | Reset | Content |
| --- | --- | --- | --- | --- |
| Input | 1 | Read | | $T$ |
| Holding | 1 | Read and write | 280 | $T_\text{open}$ |
| Holding | 2 | Read and write | 240 | $T_\text{close}$ |

![A read, then a write. In messages 1 to 4, the supervisor reads $T$ = 23.5 °C as $r$ = 235. In messages 5 to 7, it writes $r$ = 300 to set $T_\text{open}$ to 30.0 °C, and the Modbus server answers with an echo of the request.](modbus-sequence.svg)

After the write of figure 5, equation (1) gives $\Delta T$ = 30 − 24 = 6 K.

The server answers a request for another register with the exception code 2, illegal data address. It answers
nothing to a frame with a wrong checksum: the supervisor sends its request again after 1 s.

## Build

The project builds with `make` and the GNU toolchain for ARM. The same `Makefile` builds the tests with the
compiler of the computer, so a developer needs no board to change the state machine.

```sh
make          # Build the firmware
make flash    # Write it to the controller board
make test     # Run the tests on a computer
```

## Requirements

Each requirement has one test. The tests run on a computer with `make test`, with a double in place of the
motor, the probe and the two switches.

Table: Requirements and their tests.

| Number | Requirement | Section | Test |
| --- | --- | --- | --- |
| R1 | The window opens when $T$ is above $T_\text{open}$ | The window controller | `test_open_above_limit` |
| R2 | The window closes when $T$ is under $T_\text{close}$ | The window controller | `test_close_under_limit` |
| R3 | The motor stops at each limit switch | The window controller | `test_stop_at_switch` |
| R4 | A change of $T$ smaller than $\Delta T$ never moves the motor | Principle | `test_hysteresis` |
| R5 | The supervisor reads $T$ and writes the two limits | Modbus | `test_modbus_registers` |
| R6 | The two limits stay after an update of the application | Flash memory | `test_settings_kept` |

## Open points

- The time that the motor needs for a full travel is not measured yet. A limit on this time would find a
  broken switch.
- The supervisor can write $T_\text{close}$ above $T_\text{open}$. The server must refuse such a write: the
  answer to give is not chosen yet.
