---
template: manual
title: SB-4 sensor board
subtitle: Installation guide
number: SB4-IG-01
revision: B
date: 2026-12-30
status: Released
---

**Before you start**

- Switch the supply off before you connect or remove a cable.
- Touch a grounded metal part before you touch the board: static electricity can damage it.
- Use the board indoors, from 0 °C to 50 °C.

**In the box**

- One SB-4 board
- One cable W1 of 300 mm, with four wires
- Four M3 screws of 8 mm and four spacers of 5 mm

## Specifications

The SB-4 is a board that reads a temperature sensor every 2 s and shows the value on its display. It is made
for a cabinet or a wall indoors. This guide says how to mount it, connect its sensor and check that it works.
Read it once in full before you start: the whole installation takes about fifteen minutes.

Table: Characteristics of the SB-4 board.

| Characteristic | Value |
| --- | --- |
| Supply | 5.0 V, direct current |
| Supply current | 24 mA in a measurement |
| Size | 100 mm by 60 mm |
| Mounting holes | Four holes of 3.2 mm, for M3 screws |
| Sensor bus | I²C, on the connector J1 |
| Length of the cable to the sensor | 300 mm |
| Rate of measurement | One measurement every 2 s |
| Temperature of use | 0 °C to 50 °C, indoors |

## Mount the board

The board is 100 mm by 60 mm and has four mounting holes (figure 1).

![Outline of the board with its four mounting holes. Dimensions in mm.](board-outline.svg)

1. Drill four holes of 3.2 mm in the support, 90 mm apart in width and 50 mm apart in height.
2. Put one spacer on each hole.
3. Put the board on the spacers, with the connector J1 to the right.
4. Fix the board with the four M3 screws. Tighten them by hand.

> **Caution.** Do not mount the board straight on a metal support: the spacers keep the solder side away from it.

Choose a place that is dry and away from a source of heat, with 20 mm of free space around the board for the
air and for the cable. The board can be in any position. Keep the display where you can read it.

## Connect the sensor

The sensor is at the end of the cable, so it can be 300 mm away from the board: in the air flow, or against
the part whose temperature you want. The board gives the sensor its supply through the same cable.

The cable W1 goes from the connector J1 of the board to the connector J2 of the sensor (figure 2). The pins of
J2 are not in the order of J1, so the wires cross in pairs.

![Cable W1 between the board and the sensor. The wires cross in pairs.](sensor-cable.svg)

Table: Wires of the cable W1.

| Wire | Signal | Pin of J1 | Pin of J2 |
| --- | --- | --- | --- |
| Red | VCC | 1 | 2 |
| Black | GND | 2 | 1 |
| White | SDA | 3 | 4 |
| Green | SCL | 4 | 3 |

1. Check that the supply is off.
2. Plug the cable into J1. The red wire is on pin 1.
3. Plug the other end into J2 of the sensor.

The connectors have a key and go in one way only. Do not force them. Fix the cable along its path so that it
does not pull on the connectors, and keep it at least 50 mm away from power cables.

## Switch on and check

The board needs a supply of 5.0 V on its screw terminal J3, with the positive wire on the terminal marked +.
A diode protects the board if the two wires are swapped: the board then stays off, with no damage.

1. Switch the supply on. The green LED of the board comes on in less than 1 s.
2. Wait for 5 s. The LED blinks once for each measurement, every 2 s.
3. Warm the sensor with your hand. The value on the display goes up.

The value on the display is in degrees Celsius, with one decimal. It is the mean of the last four
measurements, so it follows a fast change with a delay of a few seconds. If the three checks pass, the
installation is done.

## The light of the board

The green LED says what the board does.

Table: States of the green LED.

| LED | Meaning |
| --- | --- |
| Off | The board has no supply |
| On for 5 s after the start | The board starts and looks for the sensor |
| One blink every 2 s | Normal work: one blink for each measurement |
| On, with no blink | The sensor does not answer |

## Troubleshooting

Most problems come from the supply or from the cable. Switch the supply off before you touch a connector, then
look for what you see in the first column of the table.

Table: What to do when the board does not work.

| What you see | Likely cause | What to do |
| --- | --- | --- |
| The LED stays off | No supply | Check the supply and its polarity |
| The LED is on and does not blink | The sensor does not answer | Check the cable W1, and that J2 is fully plugged |
| The value does not change | The white and green wires are swapped | Compare the cable with table 1 |
| The value jumps | The cable is too long or near a motor | Use the cable W1, away from power cables |

If the board still does not work after these checks, write down the revision printed on the board, near the
connector J1, and what the LED does, then contact the support of your supplier.

## Maintenance

The board needs no adjustment. Once a year:

1. Switch the supply off.
2. Remove the dust with a dry brush. Do not use water or a solvent.
3. Check that the four screws are tight, and that the two ends of the cable W1 are fully plugged.
4. Switch the supply on, and do the checks of the section "Switch on and check" again.

## Remove the board

1. Switch the supply off and wait for 10 s.
2. Unplug the cable W1 from J1, by its connector and not by its wires.
3. Remove the four screws, and keep the spacers with the board.

> **Recycling.** Do not put the board in household waste. Bring it to a collection point for electronic equipment.

## Revision history

Table: Revisions of this guide.

| Revision | Date | Change |
| --- | --- | --- |
| A | 2026-10-05 | First issue |
| B | 2026-12-30 | Colours of the wires of the cable W1, table of the LED |
