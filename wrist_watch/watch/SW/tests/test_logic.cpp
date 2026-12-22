// PC tests for ../binaryWatch/watch_logic.h (no hardware). Any C++11 compiler:
//   c++ -std=c++11 -Wall -Wextra -o test_logic test_logic.cpp && ./test_logic
#include <cstdio>
#include <cstring>
#include "../binaryWatch/watch_logic.h"

static int fails = 0, checks = 0;
#define CHECK(c) do { checks++; if (!(c)) { fails++; std::printf("FAIL line %d: %s\n", __LINE__, #c); } } while (0)

// A simulated watch: awake from t = 0 after a wake press, stepped every `STEP` ms like loop().
// 16 ms = the real millis() resolution at 1 MHz.
struct Sim {
  Button b; Ui u; uint32_t t; uint8_t rtcH, rtcM; bool asleep; int taps, holds, saves;
  uint8_t lastSave;
  static const uint32_t STEP = 16;
  void wake(uint8_t h, uint8_t m) { t = 100000; rtcH = h; rtcM = m; btn_init(b, true, t); ui_init(u, t);
                                    asleep = false; taps = holds = saves = 0; lastSave = 0; }
  void run(bool pressed, uint32_t ms) {
    for (uint32_t n = ms / STEP + 1; n-- && !asleep; t += STEP) {   // counts steps: t may wrap
      BtnEvent ev = btn_step(b, pressed, t, ui_hold_ms(u));
      if (ev == BTN_TAP) taps++;
      if (ev == BTN_HOLD) holds++;
      uint8_t a = ui_step(u, ev, btn_held_ms(b, t), t, rtcH, rtcM);
      if (a & (A_SAVE_HOUR | A_SAVE_MIN)) {
        saves++; lastSave = a;
        if (a & A_SAVE_HOUR) rtcH = u.setHour;
        if (a & A_SAVE_MIN) rtcM = u.setMin;
      }
      if (a & A_SLEEP) asleep = true;
    }
  }
  void tap(uint32_t down = 120, uint32_t up = 300) { run(true, down); run(false, up); }
  void bouncyTap() { for (int i = 0; i < 4; i++) { run(true, 16); run(false, 16); } run(true, 150);
                     for (int i = 0; i < 4; i++) { run(false, 16); run(true, 16); } run(false, 300); }
};

int main() {
  Sim s;

  // wake press alone: shows the time, is not a tap, sleeps after ON_MS
  s.wake(13, 59); s.run(true, 100); s.run(false, 500);
  CHECK(s.taps == 0 && s.u.mode == M_TIME && !s.asleep);
  s.run(false, ON_MS); CHECK(s.asleep);

  // a very short wake press (already released at wake + 16 ms) still shows the time and no tap
  s.wake(13, 59); s.run(false, 500); CHECK(s.taps == 0 && s.u.mode == M_TIME && !s.asleep);

  // tap -> date, tap -> time; each tap restarts the 8 s
  s.wake(13, 59); s.run(true, 100); s.run(false, 300);
  s.tap(); CHECK(s.u.mode == M_DATE && s.taps == 1);
  s.run(false, ON_MS - 1000); CHECK(!s.asleep);
  s.tap(); CHECK(s.u.mode == M_TIME && s.taps == 2);
  s.run(false, ON_MS + 100); CHECK(s.asleep);

  // contact bounce is one tap
  s.wake(1, 2); s.run(true, 100); s.run(false, 300);
  s.bouncyTap(); CHECK(s.taps == 1 && s.u.mode == M_DATE);

  // holding under 5 s does nothing but keep the display on; 5 s enters hour set
  s.wake(13, 59); s.run(true, HOLD_ENTER_MS - 200); CHECK(s.u.mode == M_TIME && s.holds == 0);
  s.run(true, 400); CHECK(s.u.mode == M_SET_HOUR && s.holds == 1 && s.u.setHour == 13 && s.u.setMin == 59);
  s.run(true, 3000); CHECK(s.holds == 1 && s.u.mode == M_SET_HOUR);   // still held: no second event
  s.run(false, 300); CHECK(s.taps == 0);                               // releasing a hold is not a tap
  s.tap(); CHECK(s.u.setHour == 14);
  s.run(false, SET_IDLE_MS + 100);                                     // leave it: saved, back to the time
  CHECK(s.saves == 1 && s.lastSave == A_SAVE_HOUR && s.rtcH == 14 && s.rtcM == 59 && s.u.mode == M_TIME);
  CHECK(!s.asleep);
  s.run(false, ON_MS + 100); CHECK(s.asleep);

  // hour wraps 23 -> 0; a full circle of 24 taps comes back
  s.wake(23, 0); s.run(true, HOLD_ENTER_MS + 100); s.run(false, 300);
  s.tap(); CHECK(s.u.setHour == 0);
  for (int i = 0; i < 23; i++) s.tap();
  CHECK(s.u.setHour == 23);

  // set mode entered but nothing changed: nothing is written
  s.wake(7, 30); s.run(true, HOLD_ENTER_MS + 100); s.run(false, SET_IDLE_MS + 400);
  CHECK(s.saves == 0 && s.u.mode == M_TIME && s.rtcH == 7 && s.rtcM == 30);

  // hour then minute: hold 1.5 s moves on, taps add minutes, hold saves both
  s.wake(7, 58); s.run(true, HOLD_ENTER_MS + 100); s.run(false, 300);
  s.tap(); s.tap(); CHECK(s.u.setHour == 9);
  s.run(true, HOLD_NEXT_MS + 100); CHECK(s.u.mode == M_SET_MIN); s.run(false, 300);
  s.tap(); s.tap(); s.tap(); CHECK(s.u.setMin == 1);                   // 58 -> 59 -> 0 -> 1
  s.run(true, HOLD_NEXT_MS + 100);
  CHECK(s.saves == 1 && s.lastSave == (A_SAVE_HOUR | A_SAVE_MIN) && s.rtcH == 9 && s.rtcM == 1);
  CHECK(s.u.mode == M_TIME);
  s.run(false, 300); CHECK(s.taps == 5);                               // the saving hold is not a tap

  // minute only, saved by leaving it
  s.wake(7, 58); s.run(true, HOLD_ENTER_MS + 100); s.run(false, 300);
  s.run(true, HOLD_NEXT_MS + 100); s.run(false, 300); s.tap();
  s.run(false, SET_IDLE_MS + 100);
  CHECK(s.saves == 1 && s.lastSave == A_SAVE_MIN && s.rtcH == 7 && s.rtcM == 59);

  // stuck button: sleeps after STUCK_MS and writes nothing, even though hour set was entered on the way
  s.wake(7, 58); s.run(true, STUCK_MS + 500); CHECK(s.asleep && s.saves == 0 && s.u.mode == M_TIME);

  // millis() wrap in the middle of a hold
  s.wake(5, 5); s.t = 0xFFFFFFFFu - 2000; btn_init(s.b, true, s.t); ui_init(s.u, s.t);
  s.run(true, HOLD_ENTER_MS + 100); CHECK(s.u.mode == M_SET_HOUR && s.holds == 1);

  // digits
  Ui u; ui_init(u, 0); TimeView tv = {23, 59, 31, 12}; uint8_t d[4];
  ui_digits(u, tv, 0, d); CHECK(d[0] == 2 && d[1] == 3 && d[2] == 5 && d[3] == 9);
  u.mode = M_DATE; ui_digits(u, tv, 0, d); CHECK(d[0] == 3 && d[1] == 1 && d[2] == 1 && d[3] == 2);
  u.mode = M_SET_HOUR; u.setHour = 0; u.setMin = 0;
  ui_digits(u, tv, 0, d); CHECK(d[0] == 0 && d[1] == 0 && d[2] == 0 && d[3] == 1);          // 00 is still visibly "set mode"
  ui_digits(u, tv, PING_MS, d); CHECK(d[2] == 1 && d[3] == 0);
  u.mode = M_SET_MIN; u.setMin = 47;
  ui_digits(u, tv, 0, d); CHECK(d[0] == 0 && d[1] == 1 && d[2] == 4 && d[3] == 7);
  // every valid time and date fits the LEDs the board has
  bool fits = true;
  for (uint8_t h = 0; h < 24; h++) for (uint8_t m = 0; m < 60; m++) {
    TimeView t2 = {h, m, (uint8_t)(1 + m % 31), (uint8_t)(1 + h % 12)}; uint8_t e[4];
    u.mode = M_TIME; ui_digits(u, t2, 0, e);
    if (e[0] * 10 + e[1] != h || e[2] * 10 + e[3] != m) fits = false;
    u.mode = M_DATE; ui_digits(u, t2, 0, e);
    if (e[0] * 10 + e[1] != t2.day || e[2] * 10 + e[3] != t2.month) fits = false;
  }
  CHECK(fits);

  // scan list
  uint8_t slots[LED_COUNT]; uint8_t one[4] = {0, 0, 0, 1};
  CHECK(build_slots(one, slots) == 1 && slots[0] == ((3 << 2) | 0));
  uint8_t full[4]; all_on(full); CHECK(build_slots(full, slots) == LED_COUNT);
  uint8_t over[4] = {0xF, 0xF, 0xF, 0xF}; CHECK(build_slots(over, slots) == LED_COUNT);  // missing LEDs are skipped
  CHECK(frame_len(0) == 8 && frame_len(3) == 8 && frame_len(8) == 8 && frame_len(9) == 9 && frame_len(13) == 13);

  // PC time command
  DateTimeFields f;
  CHECK(parse_time_cmd("T20261223140507", 15, f) && f.year == 2026 && f.month == 12 && f.day == 23
        && f.hour == 14 && f.minute == 5 && f.second == 7);
  CHECK(parse_time_cmd("T20280229235959", 15, f));          // leap day
  CHECK(!parse_time_cmd("T20270229000000", 15, f));         // not a leap year
  CHECK(!parse_time_cmd("T20261323140507", 15, f));         // month 13
  CHECK(!parse_time_cmd("T20261223240000", 15, f));         // hour 24
  CHECK(!parse_time_cmd("T2026122314050", 14, f));          // short
  CHECK(!parse_time_cmd("T2026122314050x", 15, f));         // not a digit
  CHECK(!parse_time_cmd("X20261223140507", 15, f));
  CHECK(!parse_time_cmd("T19991231235959", 15, f));         // before the DS3231's range

  std::printf("%d checks, %d failed\n", checks, fails);
  return fails ? 1 : 0;
}
