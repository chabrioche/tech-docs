---
template: datasheet
title: TH-12
subtitle: A 16-bit digital temperature sensor with an SPI bus
number: TH-12
revision: A
date: 2026-12-30
status: Released
contents: yes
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

![Block diagram. The measurement goes from left to right, in gray. The SPI port reads and writes the registers, and the comparator drives the INT pin.](block-diagram.svg)

The sensor is a silicon band-gap cell on the same die as the converter. It needs no external part and no
calibration by the user: each part is trimmed at the factory at 25 °C, and the trim value is stored in the part.
The converter is a sigma-delta converter of 16 bits. It works only for the time of a measurement, which is why
the supply current falls to 0.3 µA between two measurements.

The part measures the temperature of its own die. In still air the die follows the temperature of the board
through the pin GND and the leads, with a time constant of about 2 s. For a fast answer, solder the part on a
copper area that is tied to the object to measure. The power that the part itself puts in its die is under
150 µW in a measurement, so its own heat changes the result by less than 0.02 °C.

## Pins

![The pins of the SOIC-8 package, seen from the top. A bar above a name says that the pin is active low.](pinout.svg)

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

The four pins of the bus, CS, SCLK, MOSI and MISO, are inputs or outputs with the levels of $V_\text{DD}$. They
have no pull-up resistor inside the part. Several parts can share SCLK, MOSI and MISO when each part has its
own CS line: MISO is in high impedance while CS is high. Leave pin 7 open, or tie it to GND.

## Electrical characteristics

The values of table 2 hold for the whole range of the supply unless a condition says otherwise. A typical value
is the mean of the production at 25 °C, and it is not tested on each part. A minimum or a maximum is tested on
each part at 25 °C and is guaranteed by design over the temperature range.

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

Choose AVG from the noise that the application accepts and the time that it can wait. A thermostat for a room
needs 0.1 °C at most, so AVG = 0 is enough and a measurement takes 2 ms. A measurement of a slow drift, such as
the temperature of a crystal, gains from AVG = 3: the noise is 5 mK, and 128 ms is short against the drift.

## Typical application

The part needs two external parts only (figure 3): a capacitor on its supply and, when the alert is used, a
pull-up resistor on the INT output. Put the capacitor $C_1$ of 100 nF at less than 5 mm from the VDD pin, with
a short path to GND. Keep the part away from the parts of the board that heat, such as a regulator or a power
transistor, or cut a slot in the board between them.

![Typical application. $C_1$ is close to the VDD pin. The INT output is open drain, so it needs the resistor $R_1$ to $V_\text{DD}$.](application-circuit.svg)

When the alert ends, $R_1$ charges the capacitance $C_\text{L}$ of the INT line. The line rises with the time
constant

$$\tau = R_1 C_\text{L}$$

With $R_1$ = 10 kΩ and $C_\text{L}$ = 20 pF, $\tau$ = 200 ns.

A lower $R_1$ makes the line faster but needs more current while the alert is active: with 10 kΩ and 3.3 V, the
INT pin sinks 0.33 mA. If the alert is not used, leave IEN at 0 and leave the INT pin open.

## SPI bus

A transfer starts when CS goes low and ends when it goes high. The controller sends one command byte, then
the TH-12 or the controller sends the data of the register (figure 4).

![The frame of a transfer. In the command, R/W is 1 for a read and 0 for a write, and Address is the address of the register. The data are 1 byte for CONFIG and ID, and 2 bytes for TEMP and LIMIT, the most significant byte first.](spi-frame.svg)

![One byte on the bus, in mode 0 (CPOL = 0, CPHA = 0), the most significant bit first. The data change on the falling edge of SCLK, where the dotted lines are, and are sampled on the rising edge. MISO changes $t_\text{v}$ after the falling edge. The figure shows the order of the edges and is not to scale.](spi-read-timing.svg)

Table: Timing of the bus. The parameters are those of figure 5.

| Symbol | Parameter | Min | Max | Unit |
| --- | --- | --- | --- | --- |
| $t_\text{c}$ | Clock period | 100 | | ns |
| $t_\text{CSS}$ | CS low to the first rising edge of SCLK | 20 | | ns |
| $t_\text{su}$ | MOSI setup before the rising edge of SCLK | 10 | | ns |
| $t_\text{h}$ | MOSI hold after the rising edge of SCLK | 10 | | ns |
| $t_\text{v}$ | Falling edge of SCLK to a valid MISO | | 25 | ns |

The highest clock frequency is $f_\text{max} = 1 / t_\text{c}$ = 10 MHz. With a clock of equal halves, MISO is
valid $t_\text{c}/2 - t_\text{v}$ = 25 ns before the rising edge that samples it.

## Registers

Table: The registers.

| Address | Name | Size | Access | Reset | Content |
| --- | --- | --- | --- | --- | --- |
| 0x00 | TEMP | 16 bits | RO | 0x0000 | The temperature $D$ of equation (1), signed |
| 0x01 | CONFIG | 8 bits | RW | 0x01 | See figure 6 and table 6 |
| 0x02 | LIMIT | 16 bits | RW | 0x7FFF | The limit of the alert, in the format of TEMP |
| 0x03 | ID | 8 bits | RO | 0x12 | The identifier of the part |

![The CONFIG register. Bit 7 is on the left. Each bit has its own cell, and AVG is one field of two bits.](config-register.svg)

Table: Fields of the CONFIG register.

| Bits | Field | Access | Reset | Meaning |
| --- | --- | --- | --- | --- |
| 7 | SRST | WO | 0 | Write 1 to reset the sensor |
| 6 to 5 | Reserved | | 0 | |
| 4 | IEN | RW | 0 | 1 turns the INT pin on |
| 3 to 2 | AVG | RW | 0x0 | The number of samples is $N = 4^\text{AVG}$: see table 3 |
| 1 | OS | RW | 0 | Write 1 to start one measurement |
| 0 | SD | RW | 1 | 1 is shutdown |

A write to a reserved bit has no effect, and a reserved bit reads as 0. A write to a register that is read only
is ignored. After a reset, by the supply or by the SRST bit, the registers take the reset values of table 5 and
the part is in shutdown. The ID register lets the controller check, at the start, that the part answers and
that the bus works: it always reads 0x12.

## Operation

### One measurement

The part starts in shutdown. One measurement takes four steps:

1. Write CONFIG with OS = 1 and the AVG field that you want. The part leaves shutdown.
2. Wait for the time $t_N$ of table 3, or read CONFIG until OS is 0.
3. Read TEMP. The part is in shutdown again.
4. Compute the temperature with equation (1).

### Average supply current

Between two measurements the part needs $I_\text{SD}$ only. With one measurement every period $T_\text{m}$, the
average supply current is

$$I_\text{avg} = \frac{I_\text{DD}\,t_N + I_\text{SD}\,(T_\text{m} - t_N)}{T_\text{m}}$$

With AVG = 2, so $t_N$ = 32 ms, and one measurement every second, $I_\text{avg}$ = 1.44 + 0.29 = 1.73 µA.

### Alert

When IEN is 1, the part compares each new measurement with the LIMIT register. The INT pin goes low when TEMP is
above LIMIT, and goes high again after a measurement that is not above it. LIMIT has the format of TEMP: for a
limit of 60 °C, write $D$ = 60 × 128 = 7680 = 0x1E00.

> A reset sets LIMIT to 0x7FFF, the highest value. The alert is then never active.

## Absolute maximum ratings

A stress above these values can damage the part. They are limits for survival, not conditions of use.

Table: Absolute maximum ratings.

| Parameter | Min | Max | Unit |
| --- | --- | --- | --- |
| Supply voltage $V_\text{DD}$ | −0.3 | 4.0 | V |
| Voltage on any pin | −0.3 | $V_\text{DD}$ + 0.3 | V |
| Current into the INT pin | | 10 | mA |
| Storage temperature | −55 | 150 | °C |
| Electrostatic discharge, human body model | | 2 | kV |

## Package

The package is an SOIC-8 with a pitch of 1.27 mm. Pin 1 is next to the dot on the top.

Table: Dimensions of the package.

| Dimension | Min | Typ | Max | Unit |
| --- | --- | --- | --- | --- |
| Length of the body | 4.8 | 4.9 | 5.0 | mm |
| Width of the body | 3.8 | 3.9 | 4.0 | mm |
| Width with the leads | 5.8 | 6.0 | 6.2 | mm |
| Height | | | 1.75 | mm |
| Pitch of the leads | | 1.27 | | mm |

## Ordering information

The parts in a tube and on a reel are the same. The mark on the top of the package is `TH12`, followed by a
code of four digits for the year and the week of production.

Table: Order codes.

| Order code | Package | Packing | Quantity |
| --- | --- | --- | --- |
| TH-12-SO8-T | SOIC-8 | Tube | 100 |
| TH-12-SO8-R | SOIC-8 | Tape and reel | 2500 |

## Revision history

Table: Revisions of this datasheet.

| Revision | Date | Change |
| --- | --- | --- |
| A | 2026-12-30 | First issue |
