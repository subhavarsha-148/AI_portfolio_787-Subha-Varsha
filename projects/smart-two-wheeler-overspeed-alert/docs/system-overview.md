# System Overview

## Functional blocks
1. **Speed sensing:** An IR sensor detects wheel rotation events.
2. **Controller:** Arduino Uno reads the sensor signal and calculates rotational speed.
3. **Decision logic:** The controller compares the measured speed with a configured threshold.
4. **Speed control:** A motor driver receives the controller's command to reduce DC motor speed during an overspeed condition.
5. **Alert and display:** A GSM module is used for SMS notification; an LCD, buzzer, and LED provide local status indication.

## High-level flow
```text
IR Sensor
   |
   v
Arduino Uno -----> LCD / Buzzer / LED
   |
   +-------------> Motor Driver -----> DC Motor
   |
   +-------------> GSM Module -------> SMS to designated contact
```

## Operating sequence
- Read the IR sensor signal.
- Estimate rotational speed from the detected pulses.
- Compare the measured value with the configured threshold.
- If the threshold is exceeded, request speed reduction and trigger the alert sequence.
- Update the displayed status.

## Design details to verify from the actual prototype
- Sensor mounting and pulses-per-revolution calibration.
- Speed calculation interval and RPM conversion.
- Exact overspeed threshold and reduced-speed target used in the final demonstration.
- Motor-driver model and wiring.
- GSM module power requirements, network availability, and SMS delivery.
- Final Arduino pin mapping and LCD I2C address.

This document describes the functional concept; it does not claim road-vehicle certification or safety validation.
