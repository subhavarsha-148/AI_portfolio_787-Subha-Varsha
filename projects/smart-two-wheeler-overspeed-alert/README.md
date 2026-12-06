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
The prototype design discussed for this project uses:
- Arduino Uno
- IR sensor for speed detection
- Motor driver and DC motor
- GSM module with SIM for SMS notification
- 16x2 I2C LCD
- Buzzer and LED
- Separate power supply for the GSM module

> The exact wiring, pin assignments, and final tested configuration should be documented from the team's actual prototype before being treated as final.

## System workflow
1. The IR sensor detects wheel rotation.
2. The Arduino processes the sensor pulses and estimates rotational speed.
3. The measured speed is compared with the configured limit.
4. When overspeed is detected, the controller commands speed reduction through the motor driver.
5. The GSM module sends an SMS alert to the configured contact.
6. The LCD and alert indicators communicate the system status.

## Repository structure
- [System overview](docs/system-overview.md)
- [Hardware notes](hardware/README.md)
- [Firmware notes](firmware/README.md)

## Current status
This repository documents the academic project concept and prototype design. It is not presented as a currently maintained or fully validated product. Add the final source code, circuit diagram, prototype photographs, and test results only after checking them against the actual project work.

## Future scope
Possible extensions include GPS-based location sharing, a mobile application, cloud-based monitoring, and additional vehicle-safety features. These are future ideas, not implemented features.

## Author
A. Subha Varsha  
B.E. Electronics and Communication Engineering  
Sathyabama Institute of Science and Technology
