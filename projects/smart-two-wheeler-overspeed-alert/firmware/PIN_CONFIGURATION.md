# Pin configuration — verify before uploading

This table is a **reconstructed working pin map**, not a confirmed copy of the final wiring diagram. The earlier project notes preserve some connections, but not every Arduino pin assignment.

| Function | Arduino pin | Status / note |
|---|---:|---|
| IR sensor digital OUT | D3 | Assumed; check the actual sensor wire |
| L298N ENB (PWM) | D5 | Assumed; remove the ENB jumper if PWM control is used |
| L298N IN3 | D4 | Assumed |
| L298N IN4 | D2 | D2 appeared in the later motor-driver wiring notes |
| Buzzer | D8 | From the project wiring notes |
| LED | A1 | Later wiring draft; an earlier draft used D9 |
| GSM serial RX | A2 | SoftwareSerial RX; connect to GSM TX |
| GSM serial TX | A3 | SoftwareSerial TX; connect to GSM RX |
| LCD SDA / SCL | A4 / A5 | Arduino Uno I2C pins |
| LCD address | 0x27 | Common default; scan the I2C bus if blank |

## Settings in the sketch

- Overspeed threshold: 150 RPM
- Normal motor PWM: 200
- Reduced motor PWM: 120
- SMS is sent once per overspeed event using an `smsSent` flag.
- RPM calculation currently assumes one IR pulse per revolution. Change `PULSES_PER_REVOLUTION` if the wheel produces a different number of pulses.

## Libraries

Install these through Arduino IDE Library Manager if they are not already installed:

- LiquidCrystal I2C (the sketch uses `LiquidCrystal_I2C.h`)
- SoftwareSerial is included with the Arduino AVR core for Uno.

## Before testing

1. Confirm the pin map against the actual prototype.
2. Replace `+91XXXXXXXXXX` locally with the intended alert contact; keep the real number out of this public repository.
3. Confirm the IR sensor pulse polarity. The sketch uses FALLING; use RISING if required by the module.
4. Confirm the LCD I2C address.
5. Power the GSM module from its appropriate separate supply and connect grounds as required by the circuit.
6. Test with the small DC motor prototype only. This is not a certified vehicle speed controller.
