# Firmware Notes

## Arduino reference sketch
- [Open the reference sketch](overspeed_alert_system_reference.ino)
- [Pin configuration and verification notes](PIN_CONFIGURATION.md)

The reference sketch implements IR pulse counting, RPM calculation, threshold comparison, motor PWM reduction, LCD status, buzzer/LED indication, and one SMS per overspeed event.

**Important:** This is a reconstructed reference sketch based on the project details discussed earlier. It is not claimed to be the exact original tested program. Verify the pin map, IR pulse polarity, pulses per revolution, LCD address, GSM baud rate, and recipient number against the physical prototype before uploading.

## Project settings recorded in the sketch
- Overspeed threshold: 150 RPM
- Normal PWM: 200
- Reduced PWM: 120
- Desired reduced-speed reference discussed during the project: 100 RPM. The current sketch uses fixed PWM reduction (open-loop); it does not guarantee an exact 100 RPM.

## Required Arduino libraries
- LiquidCrystal_I2C
- SoftwareSerial (included with the Arduino Uno AVR core)

## Safety
This code is for a low-voltage DC motor demonstration only. It is not a certified vehicle speed controller and must not be connected to a road vehicle's throttle, ignition, or braking system.
