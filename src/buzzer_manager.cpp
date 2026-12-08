#include "buzzer_manager.h"
#include "config.h"
#include <Arduino.h>

// Internal state
static unsigned long beepStartTime = 0;
static unsigned long beepDuration = 0;
static bool beeping = false;

// Initialize the buzzer pin and the stop button
void buzzerInit() {
    // Buzzer pin
    pinMode(BUZZER_PIN, OUTPUT);
    digitalWrite(BUZZER_PIN, LOW);
}

// Start a non-blocking beep
void buzzerBeep() {
    digitalWrite(BUZZER_PIN, HIGH);
    beepStartTime = millis();
    beepDuration = BUZZER_FALL_DURATION_MS;
    beeping = true;
}

// Turn the buzzer off
void buzzerOff() {
    digitalWrite(BUZZER_PIN, LOW);
    beeping = false;
}

// Update buzzer
void buzzerUpdate() {
    if (!beeping) return;

    // Buzzer off by timeout
    if (millis() - beepStartTime >= beepDuration) {
        buzzerOff();
        return;
    }
}
