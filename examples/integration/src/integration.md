---
template: integration
title: RM-2 radio module
subtitle: Integration manual
number: RM2-IM-01
revision: B
date: 2026-12-30
status: Released
contents: yes
---

**Scope**

This manual is for the engineer who puts the RM-2 radio module on a host board. It gives the supply, the
connections, the start sequence, the commands of a first link and the rules for the antenna. The values of
the module itself are in its datasheet, RM2-DS-01.

**Before you start**

- Read the datasheet RM2-DS-01, revision C or later
- The host needs one UART at 115 200 baud and two free outputs
- The supply of the host must give 150 mA at 3.3 V
- Keep an area of 20 mm by 30 mm free at an edge of the host board

## Supply

The supply is the first cause of a link that does not work. Design it before the rest.

The module takes 3.3 V on its VDD pin. Its current is low in receive, and high for the 40 ms of a
transmission: the supply of the host must hold its voltage during this time.

Table: Supply of the module, seen from the host.

| Parameter | Min | Typ | Max | Unit |
| --- | --- | --- | --- | --- |
| Supply voltage | 3.0 | 3.3 | 3.6 | V |
| Current in receive | | 18 | | mA |
| Current in a transmission | | | 120 | mA |
| Current in sleep | | 2 | | µA |

- Put a capacitor of 10 µF and a capacitor of 100 nF less than 5 mm from the VDD pin.
- The voltage on VDD must not drop by more than 100 mV during a transmission.

> **Caution.** A voltage above 3.6 V on any pin damages the module.

## Connections

Table: Pins that the host connects. The direction is seen from the module.

| Pin | Name | Direction | Connect to |
| --- | --- | --- | --- |
| 1 | GND | Supply | The ground plane |
| 2 | VDD | Supply | 3.3 V |
| 3 | TXD | Output | RX of the UART of the host |
| 4 | RXD | Input | TX of the UART of the host |
| 5 | RESET | Input, active low | An output of the host, with a pull-up of 10 kΩ |
| 6 | WAKE | Input | An output of the host. Tie it to VDD when sleep is not used |
| 7 | ANT | Radio | The antenna, by a line of 50 Ω |

## Start sequence

1. Hold RESET low, then switch the supply on.
2. Wait until VDD is above 3.0 V for 10 ms, then release RESET.
3. Wait for the line `READY` on TXD. It comes in less than 200 ms.
4. Send `AT`. The module answers `OK`.

The module ignores every byte that comes before `READY`.

## First link

The UART runs at 115 200 baud, with 8 data bits, no parity and 1 stop bit. A command is one line that
ends with a carriage return.

```
AT+CH=3
OK
AT+SEND=48656C6C6F
OK
```

Table: Commands of a first link.

| Command | What it does | Answer |
| --- | --- | --- |
| `AT` | Checks the link | `OK` |
| `AT+CH=n` | Selects the channel n, from 0 to 7 | `OK` |
| `AT+SEND=data` | Sends up to 64 bytes, written in hexadecimal | `OK`, or `ERROR 2` when the module is busy |
| `AT+SLEEP` | Sleeps until WAKE goes high | None |

## Sleep and wake

In sleep, the module keeps its settings and takes 2 µA. The host drives the WAKE pin to bring it back.

1. Send `AT+SLEEP`. The module gives no answer, and its current drops in less than 5 ms.
2. Keep WAKE low for as long as the module sleeps.
3. Drive WAKE high to wake the module. It sends `READY` in less than 30 ms.
4. Wait for `READY` before the next command.

> **Caution.** A command sent before `READY` is lost. The module does not keep it.

## Software of the host

The module answers each command in less than 100 ms, except `AT+SEND`, which answers when the transmission
ends. Give the code of the host one time limit per command.

Table: Time limits and tries for the code of the host.

| Command | Time limit | When it passes |
| --- | --- | --- |
| `AT`, `AT+CH=n` | 200 ms | Send the command again, three times at most |
| `AT+SEND=data` | 500 ms | Send `AT`. With no answer, do the start sequence again |
| Wait for `READY` | 500 ms | Pull RESET low for 10 ms, then wait again |

- Send one command at a time, and wait for its answer or for its time limit.
- After `ERROR 2`, wait for 50 ms before a new `AT+SEND`.
- Count the resets that the host makes. More than one per day shows a fault of the supply: do CHK-01.

## Antenna and layout

- Put the module at an edge of the host board, with the ANT pin towards the edge.
- Keep every layer free of copper under the antenna area, 20 mm by 8 mm.
- Route ANT as a line of 50 Ω, shorter than 15 mm, with no via.
- Keep a switching regulator or a clock more than 10 mm away from this line.

The line of 50 Ω depends on the stack of the host board. On a board of 1.6 mm with two layers, it is too
wide to be practical: use a board with four layers, with the ground plane on the layer under the line. Ask
the maker of the board for the width that gives 50 Ω on its stack.

## Checks before production

Table: Checks of the design review. Write the value that you measure, then your initials.

| Check | What to check | Expected | Measured | Done |
| --- | --- | --- | --- | --- |
| CHK-01 | Voltage on VDD during a transmission | Above 3.0 V | | |
| CHK-02 | Time from the release of RESET to `READY` | Under 200 ms | | |
| CHK-03 | Length of the ANT line | Under 15 mm | | |
| CHK-04 | Copper under the antenna area | None, on every layer | | |
| CHK-05 | Level of WAKE when sleep is not used | VDD | | |

## Troubleshooting

Table: What to do when the link does not work.

| What you see | Likely cause | What to do |
| --- | --- | --- |
| No `READY` after the reset | RESET stays low, or VDD is too low | Do CHK-01, and measure RESET |
| `READY` comes, then nothing | TXD and RXD are swapped | Compare the board with table 2 |
| The module resets in a transmission | The supply drops | Do CHK-01, and add a capacitor near VDD |
| The range is short | Copper under the antenna, or a long line | Do CHK-03 and CHK-04 |
