// Binary wrist watch firmware (ATmega328P + DS3231, 13 LEDs in a 4 x 4 matrix, one button).
// Replaces simpleTime: the time is set with the button or from the PC, not by editing this file.
//
// Board settings (MiniCore, same as simpleTime):
//   ATmega328, variant 328P / 328PA, clock internal 1 MHz, BOD 1.8 V, bootloader Yes (UART0),
//   EEPROM retained, LTO disabled.  Upload: 9600 baud through the programming jig.
//   Libraries: RTClib and Adafruit BusIO from ../libraries (LowPower is no longer needed).
//
// Button
//   tap                 wake and show the time (hour : minute, one BCD digit per LED column)
//   tap again           date (day : month); tap again: back to the time. Off 8 s after the last press.
//   hold 5 s            set the hour: the hour stays lit, the bottom LEDs of the minute columns ping-pong.
//                       Each tap adds one hour. Leave it 8 s: saved (all LEDs flash once).
//   hold 1.5 s there    set the minute the same way. Hold 1.5 s again or leave it 8 s: saved.
//   An hour change writes only the RTC's hour register, so the seconds keep running untouched.
//   A minute change also zeroes the seconds. Nothing is written if nothing was changed.
//
// PC (../../programming_jig/SW/sync_time.py)
//   For 3 s after a reset the watch prints "R ..." at 9600 baud and takes one line:
//     TYYYYMMDDhhmmss   set date and time     ->  OK yyyy-mm-dd hh:mm:ss
//     ?                 report                ->  N yyyy-mm-dd hh:mm:ss lost=0|1
//
// At reset all LEDs light for 0.4 s (lamp test). If the RTC lost power (battery swap), all LEDs flash
// three times before the time is shown, until the time is set by the button or the PC.

#include <Wire.h>
#include <avr/power.h>
#include <avr/sleep.h>
#include "RTClib.h"
#include "watch_logic.h"

#define FW_NAME "binaryWatch 1"

// --- pins (the watch PCB; same as simpleTime) ---
// digit sinks  D3..D6 = PD3..PD6, LOW = on    (hour tens, hour units, minute tens, minute units)
// bit sources  D7 = PD7, D8..D10 = PB0..PB2, HIGH = on   (bit 0 .. bit 3)
// button       D2 = PD2 to ground (internal pull-up)
const uint8_t PD_LED = 0xF8;         // PD3..PD7
const uint8_t PD_ROWS = 0x78;        // PD3..PD6
const uint8_t PD_COL0 = 0x80;        // PD7
const uint8_t PB_COLS = 0x07;        // PB0..PB2
const uint8_t PD_BTN = 0x04;         // PD2

// --- timing ---
const uint8_t SLOT_TICKS = 93;       // Timer2 at 125 kHz: one LED slot = 0.75 ms (8 slots = 167 Hz)
const uint16_t LAMP_TEST_MS = 400;
const uint16_t SYNC_WINDOW_MS = 3000;   // wait this long for the PC after a reset
const uint16_t SYNC_MAX_MS = 15000;     // never stay in the PC window longer than this
const uint16_t WARN_MS = 900;        // RTC-not-set warning: three flashes of 150 ms
const uint16_t SAVED_MS = 250;       // one flash when a new time is saved
const uint16_t RTC_POLL_MS = 1000;
const uint8_t DS3231_ADDR = 0x68;

RTC_DS3231 rtc;
Button btn;
Ui ui;
TimeView view = {0, 0, 1, 1};
bool rtcOk = false;
bool timeLost = true;                // RTC stopped at some point: the time is not to be trusted
uint32_t tRtcRead = 0;
uint32_t warnUntil = 0, savedUntil = 0;
uint8_t shown[4] = {0xFF, 0xFF, 0xFF, 0xFF};   // digits now on the LEDs (0xFF = nothing loaded yet)

// --- LED scan (Timer2 interrupt lights one LED per slot) ---
volatile uint8_t scanD[LED_COUNT];   // PORTD bits PD3..PD7 for each slot
volatile uint8_t scanB[LED_COUNT];   // PORTB bits PB0..PB2 for each slot
volatile uint8_t scanLen = MIN_SLOTS;
volatile uint8_t scanIdx = 0;
volatile bool wakeFlag = false;

ISR(TIMER2_COMPA_vect) {
  uint8_t i = scanIdx;
  PORTB &= ~PB_COLS;                           // sources off first, so no wrong LED glows between writes
  PORTD = (PORTD & ~PD_LED) | scanD[i];        // new digit sink (and bit 0 source) in one write
  PORTB |= scanB[i];
  if (++i >= scanLen) i = 0;
  scanIdx = i;
}

ISR(PCINT2_vect) { wakeFlag = true; }          // button edge: only needs to wake the processor

static inline bool buttonDown() { return (PIND & PD_BTN) == 0; }

static void loadDigits(const uint8_t d[4]) {
  if (d[0] == shown[0] && d[1] == shown[1] && d[2] == shown[2] && d[3] == shown[3]) return;
  uint8_t slots[LED_COUNT];
  const uint8_t n = build_slots(d, slots);
  uint8_t pd[LED_COUNT], pb[LED_COUNT];
  for (uint8_t k = 0; k < LED_COUNT; k++) {
    pd[k] = PD_ROWS;                           // blank slot: sinks high, sources low
    pb[k] = 0;
    if (k < n) {
      const uint8_t digit = slots[k] >> 2, bitNo = slots[k] & 3;
      pd[k] = PD_ROWS & ~(uint8_t)(0x08 << digit);
      if (bitNo == 0) pd[k] |= PD_COL0;
      else pb[k] = (uint8_t)(1 << (bitNo - 1));
    }
  }
  noInterrupts();
  for (uint8_t k = 0; k < LED_COUNT; k++) {
    scanD[k] = pd[k];
    scanB[k] = pb[k];
  }
  scanLen = frame_len(n);
  scanIdx = 0;
  interrupts();
  for (uint8_t i = 0; i < 4; i++) shown[i] = d[i];
}

static void displayOn() {
  TCCR2A = bit(WGM21);                         // CTC
  OCR2A = SLOT_TICKS;
  TCNT2 = 0;
  TIMSK2 = bit(OCIE2A);
  TCCR2B = bit(CS21);                          // 1 MHz / 8
}

static void displayOff() {
  TIMSK2 = 0;
  TCCR2B = 0;
  PORTB &= ~PB_COLS;                           // every LED pin low: no current path, as simpleTime did
  PORTD &= ~PD_LED;
  shown[0] = 0xFF;                             // reload the scan tables on the next wake
}

// --- RTC ---
static void rtcWrite(uint8_t reg, const uint8_t *v, uint8_t n) {
  Wire.beginTransmission(DS3231_ADDR);
  Wire.write(reg);
  Wire.write(v, n);
  Wire.endTransmission();
}

static uint8_t rtcRead(uint8_t reg) {
  Wire.beginTransmission(DS3231_ADDR);
  Wire.write(reg);
  Wire.endTransmission();
  Wire.requestFrom(DS3231_ADDR, (uint8_t)1);
  return Wire.read();
}

static uint8_t toBcd(uint8_t v) { return (uint8_t)(((v / 10) << 4) | (v % 10)); }

static void readRtc() {
  tRtcRead = millis();
  if (!rtcOk) return;
  const DateTime now = rtc.now();
  view.hour = now.hour();
  view.minute = now.minute();
  view.day = now.day();
  view.month = now.month();
}

static void clearTimeLost() {                  // clear the DS3231 "oscillator stopped" flag
  const uint8_t status = rtcRead(0x0F);
  const uint8_t cleared = status & ~0x80;
  rtcWrite(0x0F, &cleared, 1);
  timeLost = false;
}

static void saveFromButton(uint8_t action) {
  if (!rtcOk) return;
  if (action & A_SAVE_MIN) {
    const uint8_t v[3] = {0x00, toBcd(ui.setMin), toBcd(ui.setHour)};   // seconds, minutes, hours (24 h)
    rtcWrite(0x00, v, (action & A_SAVE_HOUR) ? 3 : 2);
  } else if (action & A_SAVE_HOUR) {
    const uint8_t h = toBcd(ui.setHour);
    rtcWrite(0x02, &h, 1);                     // hour register only: the seconds are not disturbed
  }
  clearTimeLost();
}

// --- PC window after a reset ---
static void printTwo(uint8_t v) {
  if (v < 10) Serial.print('0');
  Serial.print(v);
}

static void printNow() {
  const DateTime n = rtc.now();
  Serial.print(n.year());
  Serial.print('-');
  printTwo(n.month());
  Serial.print('-');
  printTwo(n.day());
  Serial.print(' ');
  printTwo(n.hour());
  Serial.print(':');
  printTwo(n.minute());
  Serial.print(':');
  printTwo(n.second());
}

static void handleLine(const char *s, uint8_t len) {
  DateTimeFields f;
  if (!rtcOk) {
    Serial.println(F("E no RTC"));
  } else if (parse_time_cmd(s, len, f)) {
    rtc.adjust(DateTime(f.year, f.month, f.day, f.hour, f.minute, f.second));   // also clears the lost flag
    timeLost = false;
    Serial.print(F("OK "));
    printNow();
    Serial.println();
  } else if (len == 1 && s[0] == '?') {
    Serial.print(F("N "));
    printNow();
    Serial.print(F(" lost="));
    Serial.println(timeLost ? 1 : 0);
  } else {
    Serial.println(F("E bad command"));
  }
}

static void pcWindow() {
  power_usart0_enable();
  pinMode(0, INPUT_PULLUP);                    // RX floats when the watch is not on the jig
  Serial.begin(9600);
  Serial.println(F("R " FW_NAME));
  char line[20];
  uint8_t n = 0;
  const uint32_t tStart = millis();
  uint32_t tLast = tStart;
  while ((uint32_t)(millis() - tLast) < SYNC_WINDOW_MS && (uint32_t)(millis() - tStart) < SYNC_MAX_MS) {
    if (!Serial.available()) continue;
    const char c = (char)Serial.read();
    tLast = millis();
    if (c == '\n' || c == '\r') {
      if (n) handleLine(line, n);
      n = 0;
    } else if (n < sizeof(line) - 1) {
      line[n++] = c;
    } else {
      n = 0;                                   // overlong line: drop it
    }
  }
  Serial.flush();
  Serial.end();
  pinMode(0, INPUT);                           // as simpleTime left them
  pinMode(1, INPUT);
  power_usart0_disable();
}

// --- sleep ---
static void powerDown() {                      // returns on the next button edge
  wakeFlag = false;
  PCIFR = bit(PCIF2);
  PCMSK2 = bit(PCINT18);                       // PD2
  PCICR = bit(PCIE2);
  set_sleep_mode(SLEEP_MODE_PWR_DOWN);
  noInterrupts();
  if (!wakeFlag) {                             // an edge that came in just now is not lost
    sleep_enable();
    sleep_bod_disable();
    interrupts();
    sleep_cpu();
    sleep_disable();
  }
  interrupts();
  PCICR = 0;
}

static bool pressedWithin(uint8_t ms) {        // a press, or only a release / bounce?
  const uint32_t t0 = millis();
  do {
    if (buttonDown()) return true;
  } while ((uint32_t)(millis() - t0) <= ms);
  return false;
}

static void sleepUntilPress() {
  displayOff();
  do {
    powerDown();
  } while (!pressedWithin(40));                // millis() steps 16 ms at 1 MHz: 40 covers any bounce
  const uint32_t now = millis();
  btn_init(btn, true, now);
  ui_init(ui, now);
  readRtc();
  savedUntil = now;
  warnUntil = (timeLost || !rtcOk) ? now + WARN_MS : now;
  displayOn();
}

static void idle() {                           // doze until the next interrupt (LED slot or millis tick)
  set_sleep_mode(SLEEP_MODE_IDLE);
  noInterrupts();
  sleep_enable();
  interrupts();
  sleep_cpu();
  sleep_disable();
}

static void refreshDisplay(uint32_t now) {
  uint8_t d[4];
  if ((int32_t)(warnUntil - now) > 0) {        // not-set warning: on / off every 150 ms
    if ((((uint32_t)(warnUntil - now)) / 150) & 1) all_on(d);
    else d[0] = d[1] = d[2] = d[3] = 0;
  } else if ((int32_t)(savedUntil - now) > 0) {
    all_on(d);
  } else {
    ui_digits(ui, view, now, d);
  }
  loadDigits(d);
}

void setup() {
  ADCSRA = 0;                                  // ADC never used
  power_adc_disable();
  power_spi_disable();
  power_timer1_disable();

  DDRD = (DDRD & ~PD_BTN) | PD_LED;            // LED pins out, button in
  DDRB |= PB_COLS;
  PORTD = (PORTD & ~PD_LED) | PD_BTN;          // LEDs off, button pull-up on
  PORTB &= ~PB_COLS;

  uint8_t d[4];                                // lamp test: a sign of life after a reset or battery swap
  all_on(d);
  loadDigits(d);
  displayOn();
  delay(LAMP_TEST_MS);
  displayOff();

#if defined(WIRE_TIMEOUT)                      // MiniCore: only with the build flag -DWIRE_TIMEOUT (flash.ps1 sets it)
  Wire.setWireTimeout(25000, true);            // a stuck bus must not hang the watch awake
#endif
  rtcOk = rtc.begin();
  Wire.setClock(25000);                        // the core's default underflows at 1 MHz and gives 1.9 kHz
  if (rtcOk) {
    timeLost = rtc.lostPower();
    rtc.disable32K();                          // unused outputs off
    rtc.writeSqwPinMode(DS3231_OFF);
  }

  pcWindow();
  sleepUntilPress();
}

void loop() {
  const uint32_t now = millis();
  const BtnEvent ev = btn_step(btn, buttonDown(), now, ui_hold_ms(ui));
  if ((uint32_t)(now - tRtcRead) >= RTC_POLL_MS) readRtc();

  const uint8_t action = ui_step(ui, ev, btn_held_ms(btn, now), now, view.hour, view.minute);
  if (action & (A_SAVE_HOUR | A_SAVE_MIN)) {
    saveFromButton(action);
    readRtc();
    savedUntil = now + SAVED_MS;
  }
  if (action & A_SLEEP) {
    sleepUntilPress();
    return;
  }
  refreshDisplay(now);
  idle();
}
