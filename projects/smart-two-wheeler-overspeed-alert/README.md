# Smart Two-Wheeler Overspeed Detection and Automatic Alert System

## Project overview
This academic project explores a system that detects overspeed conditions in a two-wheeler, reduces the motor speed automatically, and sends an SMS alert to a designated contact.

**Project type:** Academic project (Universal Human Values subject)

## Objectives
- Detect when the measured wheel speed exceeds a defined threshold.
- Trigger an automatic speed-reduction response.
- Notify a designated contact through an SMS alert.
- Display speed/status information to the user.

## Proposed hardware
- Arduino Uno
- IR sensor for speed detection (the prototype uses IR, not Hall-effect)
- L298N motor driver and DC motor with wheel
- GSM module with SIM for SMS notification
- 16x2 I2C LCD
- Buzzer and LED
- Separate power supply for the GSM module

The repository includes a reference pin map that must be checked against the final prototype wiring before uploading firmware.

## System workflow
1. The IR sensor detects wheel rotation.
2. The Arduino processes the sensor pulses and estimates rotational speed.
3. The measured speed is compared with the configured limit.
4. When overspeed is detected, the controller commands speed reduction through the motor driver.
5. The GSM module sends an SMS alert to the configured contact.
6. The LCD and alert indicators communicate the system status.

## Prototype photograph

![Project prototype showing the LCD, motor/wheel and wiring](docs/prototype-photo.jpg)

The photograph is taken from the project's submitted report and shows part of the physical demonstration setup.

## Repository structure
- [System overview](docs/system-overview.md)
- [Hardware notes](hardware/README.md)
- [Firmware notes](firmware/README.md)
- [Arduino reference sketch](firmware/overspeed_alert_system_reference.ino)
- [Pin configuration and verification notes](firmware/PIN_CONFIGURATION.md)

## Current status
The repository contains project documentation, a prototype photograph, and a reconstructed Arduino reference sketch based on the project details discussed earlier. The sketch is not claimed to be the exact original tested program. Verify the pin map, sensor pulse polarity, LCD address, and GSM settings against the physical prototype before use.

## Future scope
Possible extensions include GPS-based location sharing, a mobile application, cloud-based monitoring, and additional vehicle-safety features. These are future ideas, not implemented features.

## Author
A. Subha Varsha  
B.E. Electronics and Communication Engineering  
Sathyabama Institute of Science and Technology
