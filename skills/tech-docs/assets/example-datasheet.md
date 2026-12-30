---
template: datasheet
title: TH-12
subtitle: A 16-bit digital temperature sensor with an SPI bus
number: TH-12
revision: A
date: 2026-12-30
status: Released
---

**Features**

- Range from −40 °C to +125 °C
- Accuracy of ±0.2 °C from 0 °C to 70 °C
- Signed word of 16 bits, one step is 1/128 °C
- Average of 1, 4, 16 or 64 samples: noise from 40 mK to 5 mK r.m.s.
- SPI bus in mode 0, up to 10 MHz
- Alert output INT, open drain, with a limit register
- Supply from 1.8 V to 3.6 V
- 45 µA in a measurement, 0.3 µA in shutdown
- Package SOIC-8

**Description**

The TH-12 measures its own temperature from −40 °C to +125 °C and gives it as a signed word of
16 bits, in steps of 1/128 °C, on an SPI bus in mode 0. An average of 1 to 64 samples lowers the noise from
40 mK to 5 mK r.m.s. An open-drain output signals a temperature above a limit. The part needs 45 µA in a
measurement and 0.3 µA in shutdown, from 1.8 V to 3.6 V.

## Description

A sensor feeds a converter of 16 bits (figure 1). The average of $N$ samples goes to the TEMP register, and a
comparator turns the INT pin on when this average is above the LIMIT register. The temperature follows from
the signed value $D$ of the TEMP register:

$$T = \frac{D}{128}\ \text{°C}$$

For example, $D$ = 0x0BC0 = 3008 gives $T$ = 23.5 °C, and $D$ = 0xF600 = −2560 gives $T$ = −20 °C.

![Block diagram. The measurement goes from left to right, in gray. The SPI port reads and writes the registers, and the comparator drives the INT pin.](example-datasheet-block-diagram.svg)

## Pins

![The pins of the SOIC-8 package, seen from the top. A bar above a name says that the pin is active low.](example-datasheet-pinout.svg)

Table: Function of each pin.

| Pin | Name | Type | Function |
| --- | --- | --- | --- |
| 1 | CS | Input | Chip select, active low |
| 2 | SCLK | Input | Serial clock |
| 3 | MOSI | Input | Data input |
| 4 | GND | Supply | Ground |
| 5 | MISO | Output | Data output, high impedance when CS is high |
| 6 | INT | Output | Alert interrupt, active low, open drain |
| 7 | NC | | Not connected |
| 8 | VDD | Supply | Supply |

## Electrical characteristics

Table: Characteristics at $V_\text{DD}$ = 3.3 V and 25 °C, unless a condition says otherwise.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| --- | --- | --- | --- | --- | --- | --- |
| Supply voltage | $V_\text{DD}$ | | 1.8 | 3.3 | 3.6 | V |
| Supply current | $I_\text{DD}$ | In a measurement | | 45 | | µA |
| Supply current | $I_\text{SD}$ | In shutdown | | 0.3 | | µA |
| Temperature range | $T$ | | −40 | | 125 | °C |
| Accuracy | | 0 °C to 70 °C | −0.2 | | 0.2 | °C |
| Resolution | | | | 1/128 | | °C |
| Noise of one sample | $\sigma_1$ | r.m.s. | | 40 | | mK |
| Time of one sample | $t_1$ | | | 2 | | ms |

The samples of one measurement are independent, so the average of $N$ samples has the noise and the time

$$\sigma_N = \frac{\sigma_1}{\sqrt{N}}, \qquad t_N = N\,t_1$$

Table: Noise and time of a measurement for each value of the AVG field, from equation (2).

| AVG | $N$ | $\sigma_N$ (mK) | $t_N$ (ms) |
| --- | --- | --- | --- |
| 0 | 1 | 40 | 2 |
| 1 | 4 | 20 | 8 |
| 2 | 16 | 10 | 32 |
| 3 | 64 | 5 | 128 |
