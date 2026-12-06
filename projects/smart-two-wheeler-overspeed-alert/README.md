# Smart Two-Wheeler Overspeed Detection, Automatic Deceleration and Alert System

## Project overview
An Arduino Uno-based academic prototype designed to detect wheel overspeed, demonstrate automatic motor-speed reduction through PWM control, and send an SMS alert to a designated contact.

**Project type:** Academic project (Universal Human Values subject)

## Hardware and modules
- Arduino Uno
- IR sensor for wheel-speed pulse detection
- Motor driver and DC motor with wheel
- PWM motor control for the speed-reduction demonstration
- GSM module with SIM for SMS notification
- 16x2 I2C LCD for status display
- Buzzer and LED for local alerts
- Separate power supply for the GSM module

## System workflow
1. The IR sensor detects wheel rotation and provides pulses to the Arduino.
2. The Arduino processes the pulses to estimate rotational speed.
3. The measured speed is compared with the configured overspeed threshold.
4. When overspeed is detected, the Arduino changes the PWM motor-control output to demonstrate automatic speed reduction through the motor driver.
5. The GSM module sends an SMS alert to the configured contact.
6. The LCD, buzzer and LED provide status and local alerts.

## Prototype photograph

![Actual project prototype showing Arduino Uno, LCD, IR sensor, motor and GSM/motor-driver modules](docs/prototype-photo.jpg)

The photograph shows the physical demonstration setup used for the academic project.

## Repository contents
- [System overview](docs/system-overview.md)
- [Hardware notes](hardware/README.md)
- [Firmware notes](firmware/README.md)
- [Arduino reference sketch](firmware/overspeed_alert_system_reference.ino)
- [Pin configuration and verification notes](firmware/PIN_CONFIGURATION.md)

## Implementation note
The repository includes project documentation and a reconstructed Arduino reference sketch based on the available project details. The sketch is not represented as the exact original tested program. Verify the pin map, sensor pulse polarity, pulses per revolution, LCD address and GSM settings against the physical prototype before use.

## Safety note
This is a low-voltage DC motor demonstration prototype. It is not a validated vehicle braking, throttle or ignition-control system and must not be connected to a road-going vehicle.

## Future scope
Possible extensions include GPS-based location sharing, a mobile application and cloud-based monitoring. These are future ideas, not implemented features.

## Author
A. Subha Varsha  
B.E. Electronics and Communication Engineering  
Sathyabama Institute of Science and Technology
