// Binary watch logic with no hardware in it: button, modes, digits, LED scan list, time-command parser.
// The sketch (binaryWatch.ino) feeds it the button level and millis(); the PC tests in ../tests/ do the same.
// Fixed-width types only, so it behaves the same on the 8-bit AVR and on a PC.
#ifndef WATCH_LOGIC_H
#define WATCH_LOGIC_H

#include <stdint.h>

// ---------- timing (ms) ----------
const uint16_t DEBOUNCE_MS = 25;      // a level must hold this long to count
const uint16_t HOLD_ENTER_MS = 5000;  // hold this long on the time / date view to start setting (user: 5 s)
const uint16_t HOLD_NEXT_MS = 1500;   // hold this long while setting: hour -> minute -> save
const uint16_t ON_MS = 8000;          // time / date stays on this long after the last press
const uint16_t SET_IDLE_MS = 8000;    // while setting: no press for this long = save and leave
const uint16_t STUCK_MS = 30000;      // button held this long = stuck (pocket, strap): sleep anyway
const uint16_t PING_MS = 250;         // set mode: the field that is NOT being set ping-pongs at this rate

// ---------- button ----------
enum BtnEvent : uint8_t { BTN_NONE, BTN_TAP, BTN_HOLD };

struct Button {
  bool stable;       // debounced level, true = pressed
  bool lastRaw;
  bool holdFired;    // BTN_HOLD already sent for this press
  bool swallow;      // this press woke the watch: its release is not a tap
  uint32_t tChange;  // last raw change
  uint32_t tPress;   // start of the current debounced press
};

// pressed = true when the watch was just woken by this press.
inline void btn_init(Button &b, bool pressed, uint32_t now) {
  b.stable = b.lastRaw = pressed;
  b.holdFired = false;
  b.swallow = pressed;
  b.tChange = b.tPress = now;
}

// Call often. raw = button level now (true = pressed), holdMs = hold time that applies in the current mode.
inline BtnEvent btn_step(Button &b, bool raw, uint32_t now, uint16_t holdMs) {
  if (raw != b.lastRaw) {
    b.lastRaw = raw;
    b.tChange = now;
  }
  if (raw != b.stable && (uint32_t)(now - b.tChange) >= DEBOUNCE_MS) {
    b.stable = raw;
    if (raw) {
      b.tPress = b.tChange;
      b.holdFired = false;
      b.swallow = false;
    } else if (b.swallow) {
      b.swallow = false;
    } else if (!b.holdFired) {
      return BTN_TAP;
    }
  }
  if (b.stable && !b.holdFired && (uint32_t)(now - b.tPress) >= holdMs) {
    b.holdFired = true;
    return BTN_HOLD;
  }
  return BTN_NONE;
}

// How long the button has been held (0 when released).
inline uint32_t btn_held_ms(const Button &b, uint32_t now) { return b.stable ? (uint32_t)(now - b.tPress) : 0; }

// ---------- modes ----------
enum Mode : uint8_t { M_TIME, M_DATE, M_SET_HOUR, M_SET_MIN };

enum : uint8_t {         // ui_step result, bit flags
  A_NONE = 0,
  A_SLEEP = 1,           // display off, power down
  A_SAVE_HOUR = 2,       // write Ui.setHour to the RTC hour register
  A_SAVE_MIN = 4         // write Ui.setMin to the RTC and zero its seconds
};

struct Ui {
  Mode mode;
  uint32_t tActivity;    // last press, release or hold
  uint8_t setHour, setMin;
  bool hourDirty, minDirty;
};

inline void ui_init(Ui &u, uint32_t now) {
  u.mode = M_TIME;
  u.tActivity = now;
  u.setHour = u.setMin = 0;
  u.hourDirty = u.minDirty = false;
}

inline uint16_t ui_hold_ms(const Ui &u) {
  return (u.mode == M_SET_HOUR || u.mode == M_SET_MIN) ? HOLD_NEXT_MS : HOLD_ENTER_MS;
}

inline uint8_t ui_save(Ui &u, uint32_t now) {   // leave set mode, report what changed
  uint8_t a = A_NONE;
  if (u.hourDirty) a |= A_SAVE_HOUR;
  if (u.minDirty) a |= A_SAVE_MIN;
  u.hourDirty = u.minDirty = false;
  u.mode = M_TIME;
  u.tActivity = now;
  return a;
}

// ev = button event, heldMs = btn_held_ms(), curHour / curMin = RTC time now (used when set mode starts).
inline uint8_t ui_step(Ui &u, BtnEvent ev, uint32_t heldMs, uint32_t now, uint8_t curHour, uint8_t curMin) {
  if (heldMs >= STUCK_MS) {             // stuck button: drop any unsaved change and sleep
    u.hourDirty = u.minDirty = false;
    u.mode = M_TIME;
    return A_SLEEP;
  }
  if (ev != BTN_NONE || heldMs > 0) u.tActivity = now;

  switch (u.mode) {
    case M_TIME:
    case M_DATE:
      if (ev == BTN_TAP) {
        u.mode = (u.mode == M_TIME) ? M_DATE : M_TIME;
      } else if (ev == BTN_HOLD) {
        u.mode = M_SET_HOUR;
        u.setHour = curHour;
        u.setMin = curMin;
        u.hourDirty = u.minDirty = false;
      } else if ((uint32_t)(now - u.tActivity) >= ON_MS) {
        return A_SLEEP;
      }
      break;
    case M_SET_HOUR:
      if (ev == BTN_TAP) {
        u.setHour = (uint8_t)((u.setHour + 1) % 24);
        u.hourDirty = true;
      } else if (ev == BTN_HOLD) {
        u.mode = M_SET_MIN;
      } else if ((uint32_t)(now - u.tActivity) >= SET_IDLE_MS) {
        return ui_save(u, now);
      }
      break;
    case M_SET_MIN:
      if (ev == BTN_TAP) {
        u.setMin = (uint8_t)((u.setMin + 1) % 60);
        u.minDirty = true;
      } else if (ev == BTN_HOLD || (uint32_t)(now - u.tActivity) >= SET_IDLE_MS) {
        return ui_save(u, now);
      }
      break;
  }
  return A_NONE;
}

// ---------- display ----------
// Four BCD digits, left to right: hour tens, hour units, minute tens, minute units (or day, month).
// The board only has the LEDs a clock needs: 2, 4, 3 and 4 per digit (13 in all).
const uint8_t DIGIT_MASK[4] = {0x3, 0xF, 0x7, 0xF};
const uint8_t LED_COUNT = 13;
const uint8_t MIN_SLOTS = 8;   // a frame has at least this many slots, so up to 8 lit LEDs are equally bright

struct TimeView {
  uint8_t hour, minute, day, month;
};

inline void two_digits(uint8_t v, uint8_t &tens, uint8_t &units) {
  tens = (uint8_t)(v / 10);
  units = (uint8_t)(v % 10);
}

// What the four digits show in this mode. phaseMs = millis(), for the ping-pong marker in set mode.
inline void ui_digits(const Ui &u, const TimeView &t, uint32_t phaseMs, uint8_t d[4]) {
  const bool ping = ((phaseMs / PING_MS) & 1) != 0;
  switch (u.mode) {
    case M_TIME:
      two_digits(t.hour, d[0], d[1]);
      two_digits(t.minute, d[2], d[3]);
      break;
    case M_DATE:
      two_digits(t.day, d[0], d[1]);
      two_digits(t.month, d[2], d[3]);
      break;
    case M_SET_HOUR:           // hour steady, bottom LEDs of the minute digits ping-pong
      two_digits(u.setHour, d[0], d[1]);
      d[2] = ping ? 1 : 0;
      d[3] = ping ? 0 : 1;
      break;
    case M_SET_MIN:            // minute steady, bottom LEDs of the hour digits ping-pong
      d[0] = ping ? 1 : 0;
      d[1] = ping ? 0 : 1;
      two_digits(u.setMin, d[2], d[3]);
      break;
  }
  for (uint8_t i = 0; i < 4; i++) d[i] &= DIGIT_MASK[i];
}

inline void all_on(uint8_t d[4]) {
  for (uint8_t i = 0; i < 4; i++) d[i] = DIGIT_MASK[i];
}

// Lit LEDs as a list of (digit << 2 | bit). Returns the count (0..13). The scan lights one per slot.
inline uint8_t build_slots(const uint8_t d[4], uint8_t slots[LED_COUNT]) {
  uint8_t n = 0;
  for (uint8_t i = 0; i < 4; i++)
    for (uint8_t j = 0; j < 4; j++)
      if ((d[i] & DIGIT_MASK[i]) & (1 << j)) slots[n++] = (uint8_t)((i << 2) | j);
  return n;
}

inline uint8_t frame_len(uint8_t lit) { return lit > MIN_SLOTS ? lit : MIN_SLOTS; }

// ---------- time command from the PC ----------
struct DateTimeFields {
  uint16_t year;
  uint8_t month, day, hour, minute, second;
};

inline uint8_t days_in_month(uint16_t y, uint8_t m) {
  static const uint8_t dm[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
  if (m == 2 && (y % 4 == 0) && (y % 100 != 0 || y % 400 == 0)) return 29;
  return dm[m - 1];
}

// "TYYYYMMDDhhmmss" (15 characters). The DS3231 covers 2000-2099.
inline bool parse_time_cmd(const char *s, uint8_t len, DateTimeFields &f) {
  if (len != 15 || s[0] != 'T') return false;
  uint8_t v[14];
  for (uint8_t i = 0; i < 14; i++) {
    if (s[i + 1] < '0' || s[i + 1] > '9') return false;
    v[i] = (uint8_t)(s[i + 1] - '0');
  }
  f.year = (uint16_t)(v[0] * 1000 + v[1] * 100 + v[2] * 10 + v[3]);
  f.month = (uint8_t)(v[4] * 10 + v[5]);
  f.day = (uint8_t)(v[6] * 10 + v[7]);
  f.hour = (uint8_t)(v[8] * 10 + v[9]);
  f.minute = (uint8_t)(v[10] * 10 + v[11]);
  f.second = (uint8_t)(v[12] * 10 + v[13]);
  if (f.year < 2000 || f.year > 2099 || f.month < 1 || f.month > 12) return false;
  if (f.day < 1 || f.day > days_in_month(f.year, f.month)) return false;
  return f.hour < 24 && f.minute < 60 && f.second < 60;
}

#endif
