# Firmware Notes

The firmware is intended to coordinate speed measurement, overspeed detection, motor-speed reduction, local indication, and GSM SMS notification.

## Firmware modules
1. Read IR sensor pulses.
2. Calculate rotational speed (RPM).
3. Compare RPM with the configured threshold.
4. Command the motor driver during overspeed.
5. Update the LCD and local indicators.
6. Send an SMS alert according to the alert logic.

## Before publishing source code
- [ ] Add the actual Arduino sketch used in the prototype.
- [ ] Record the Arduino IDE version and required libraries.
- [ ] Document the confirmed pin mapping.
- [ ] Document the RPM calculation and calibration.
- [ ] Explain how repeated SMS alerts are prevented or managed.
- [ ] Include test observations for normal-speed and overspeed conditions.

No firmware source file is included yet because the final tested sketch has not been supplied in this repository.
