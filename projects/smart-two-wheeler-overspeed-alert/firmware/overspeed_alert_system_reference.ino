/*
  Smart Two-Wheeler Overspeed Detection and Automatic Alert System
  Reconstructed reference sketch based on the project details discussed earlier.

  IMPORTANT:
  - This is not a recovered copy of the original tested sketch.
  - Verify every pin against your final prototype wiring before uploading.
  - Intended for the low-voltage DC motor demonstration prototype only.
    Do not connect this experimental circuit to a real road vehicle's
    throttle, ignition, braking, or safety-critical controls.
*/

#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <SoftwareSerial.h>

// ---------------- PIN CONFIGURATION ----------------
// Check firmware/PIN_CONFIGURATION.md before powering the circuit.
const byte IR_SENSOR_PIN = 3;    // IR sensor digital OUT (assumed D3)
const byte MOTOR_EN_PIN  = 5;    // L298N ENB / PWM (assumed D5)
const byte MOTOR_IN3_PIN = 4;    // L298N IN3 for OUT3/OUT4 motor channel
const byte MOTOR_IN4_PIN = 2;    // L298N IN4 (D2 from earlier wiring notes)
const byte LED_PIN       = A1;   // LED (later wiring draft)
const byte BUZZER_PIN    = 8;    // Buzzer

// SoftwareSerial constructor order is Arduino RX, Arduino TX.
// Connect GSM TX -> Arduino A2 and GSM RX -> Arduino A3.
SoftwareSerial gsm(A2, A3);

// Change 0x27 if your I2C LCD uses another address (often 0x3F).
LiquidCrystal_I2C lcd(0x27, 16, 2);

// ---------------- PROJECT SETTINGS ----------------
const unsigned int RPM_LIMIT = 150;
const byte NORMAL_PWM = 200;
const byte REDUCED_PWM = 120;

// Set this to the number of IR pulses generated per wheel revolution.
// The current value assumes one detectable mark/pulse per revolution.
const byte PULSES_PER_REVOLUTION = 1;

// Replace this placeholder locally. Do not commit a real phone number
// to a public repository.
const char ALERT_PHONE_NUMBER[] = "+91XXXXXXXXXX";

volatile unsigned long pulseCount = 0;
unsigned long lastSampleTime = 0;
unsigned int currentRPM = 0;
bool smsSent = false;

void countIRPulse() {
  pulseCount++;
}

void setMotorPWM(byte pwmValue) {
  // Fixed direction for the small DC motor connected to L298N OUT3/OUT4.
  digitalWrite(MOTOR_IN3_PIN, HIGH);
  digitalWrite(MOTOR_IN4_PIN, LOW);
  analogWrite(MOTOR_EN_PIN, pwmValue);
}

void sendOverspeedSMS(unsigned int rpmValue) {
  gsm.println("AT");
  delay(500);
  gsm.println("AT+CMGF=1");  // SMS text mode
  delay(500);

  gsm.print("AT+CMGS=\"");
  gsm.print(ALERT_PHONE_NUMBER);
  gsm.println("\"");
  delay(700);

  gsm.print("Alert: overspeed detected. Measured speed: ");
  gsm.print(rpmValue);
  gsm.println(" RPM.");
  gsm.write(26);             // Ctrl+Z sends the SMS
  delay(3000);
}

void updateLCD(bool overspeed) {
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Speed: ");
  lcd.print(currentRPM);
  lcd.print(" RPM");

  lcd.setCursor(0, 1);
  if (overspeed) {
    lcd.print("OVERSPEED ALERT");
  } else {
    lcd.print("Speed: NORMAL");
  }
}

void setup() {
  pinMode(IR_SENSOR_PIN, INPUT_PULLUP);
  pinMode(MOTOR_EN_PIN, OUTPUT);
  pinMode(MOTOR_IN3_PIN, OUTPUT);
  pinMode(MOTOR_IN4_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);

  digitalWrite(LED_PIN, LOW);
  digitalWrite(BUZZER_PIN, LOW);

  Serial.begin(9600);
  gsm.begin(9600);

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Two-Wheeler");
  lcd.setCursor(0, 1);
  lcd.print("Safety System");

  setMotorPWM(NORMAL_PWM);

  // FALLING is used for an active-low IR module output.
  // Change to RISING if your sensor produces a rising-edge pulse.
  attachInterrupt(digitalPinToInterrupt(IR_SENSOR_PIN), countIRPulse, FALLING);

  delay(1500);
  lcd.clear();
  lastSampleTime = millis();
}

void loop() {
  if (millis() - lastSampleTime >= 1000UL) {
    unsigned long pulses;

    noInterrupts();
    pulses = pulseCount;
    pulseCount = 0;
    interrupts();

    lastSampleTime += 1000UL;

    if (PULSES_PER_REVOLUTION > 0) {
      currentRPM = (pulses * 60UL) / PULSES_PER_REVOLUTION;
    } else {
      currentRPM = 0;
    }

    const bool overspeed = (currentRPM > RPM_LIMIT);

    if (overspeed) {
      setMotorPWM(REDUCED_PWM);
      digitalWrite(LED_PIN, HIGH);
      digitalWrite(BUZZER_PIN, HIGH);

      // Send one SMS for each overspeed event, not continuously.
      if (!smsSent) {
        sendOverspeedSMS(currentRPM);
        smsSent = true;
      }
    } else {
      setMotorPWM(NORMAL_PWM);
      digitalWrite(LED_PIN, LOW);
      digitalWrite(BUZZER_PIN, LOW);
      smsSent = false;
    }

    updateLCD(overspeed);

    Serial.print("RPM: ");
    Serial.print(currentRPM);
    Serial.print(" | Status: ");
    Serial.println(overspeed ? "OVERSPEED" : "NORMAL");
  }
}
