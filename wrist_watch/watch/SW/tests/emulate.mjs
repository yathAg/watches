// Runs the compiled binaryWatch hex in an emulated ATmega328P at 1 MHz with a mock DS3231 on I2C.
//   npm i avr8js          (next to this file, or in any parent folder)
//   node emulate.mjs <path to binaryWatch.ino.hex>      see ../README.md
import fs from 'node:fs';
import { CPU, avrInstruction, AVRIOPort, portBConfig, portCConfig, portDConfig, AVRTimer, timer0Config,
         timer2Config, AVRUSART, usart0Config, AVRTWI, twiConfig } from 'avr8js';

const HEX = process.argv[2];
const F = 1_000_000;
let fails = 0, checks = 0;
const check = (ok, what, detail = '') => { checks++; if (!ok) fails++; console.log(`${ok ? 'ok  ' : 'FAIL'} ${what}${detail ? '  [' + detail + ']' : ''}`); };

function loadHex(path) {
  const prog = new Uint8Array(0x8000);
  for (const line of fs.readFileSync(path, 'utf8').split(/\r?\n/)) {
    if (line[0] !== ':') continue;
    const n = parseInt(line.substr(1, 2), 16), addr = parseInt(line.substr(3, 4), 16), type = parseInt(line.substr(7, 2), 16);
    if (type === 0) for (let i = 0; i < n; i++) prog[addr + i] = parseInt(line.substr(9 + i * 2, 2), 16);
  }
  return prog;
}

function makeWatch(regsInit) {
  const cpu = new CPU(new Uint16Array(loadHex(HEX).buffer));
  const portB = new AVRIOPort(cpu, portBConfig), portC = new AVRIOPort(cpu, portCConfig), portD = new AVRIOPort(cpu, portDConfig);
  new AVRTimer(cpu, timer0Config); new AVRTimer(cpu, timer2Config);
  const usart = new AVRUSART(cpu, usart0Config, F);
  const twi = new AVRTWI(cpu, twiConfig, F);
  const w = { cpu, portD, usart, twi, tx: '', regs: Uint8Array.from(regsInit), writes: [], ptr: 0, first: false,
              on: new Float64Array(16), lastCycles: 0, lit: [], multi: 0 };
  usart.onByteTransmit = (b) => { w.tx += String.fromCharCode(b); };
  twi.eventHandler = {
    start() { twi.completeStart(); },
    stop() { twi.completeStop(); },
    connectToSlave(addr, write) { w.first = write; twi.completeConnect(addr === 0x68); },
    writeByte(v) { if (w.first) { w.ptr = v; w.first = false; } else { w.writes.push([w.ptr, v]); w.regs[w.ptr++] = v; } twi.completeWrite(true); },
    readByte() { twi.completeRead(w.regs[w.ptr++ % w.regs.length]); },
  };
  const litNow = () => {
    const d = cpu.data, PORTB = d[0x25], DDRB = d[0x24], PORTD = d[0x2b], DDRD = d[0x2a], out = [];
    for (let i = 0; i < 4; i++) {
      const rb = 1 << (3 + i);
      if (!(DDRD & rb) || (PORTD & rb)) continue;                    // digit sink must be an output driven low
      for (let j = 0; j < 4; j++) {
        const high = j === 0 ? (DDRD & 0x80) && (PORTD & 0x80) : (DDRB & (1 << (j - 1))) && (PORTB & (1 << (j - 1)));
        if (high) out.push(i * 4 + j);
      }
    }
    return out;
  };
  const sample = () => {
    const dt = cpu.cycles - w.lastCycles;
    for (const k of w.lit) w.on[k] += dt;
    if (w.lit.length > 1) w.multi += dt;
    w.lastCycles = cpu.cycles; w.lit = litNow();
  };
  portB.addListener(sample); portD.addListener(sample);
  // SLEEP is a no-op in avr8js, so model it here: idle = clock runs, CPU waits for any interrupt;
  // power-down = everything stops until a pin interrupt (the harness changes pins between run() calls).
  w.sleeping = 0; w.idleCycles = 0; w.awakeCycles = 0; w.pdEntries = 0;
  w.run = (ms) => {
    let budget = ms * 1000;
    while (budget > 0) {
      if (w.sleeping === 2) {
        const pc = cpu.pc; cpu.tick();
        if (cpu.pc !== pc) w.sleeping = 0; else budget = 0;
        continue;
      }
      if (w.sleeping === 1) {
        const pc = cpu.pc; cpu.cycles++; budget--; w.idleCycles++; cpu.tick();
        if (cpu.pc !== pc) w.sleeping = 0;
        continue;
      }
      const c0 = cpu.cycles, op = cpu.progMem[cpu.pc];
      avrInstruction(cpu);
      const pc = cpu.pc; cpu.tick();
      if (op === 0x9588 && (cpu.data[0x53] & 1) && cpu.pc === pc) {
        w.sleeping = ((cpu.data[0x53] >> 1) & 7) === 0 ? 1 : 2;
        if (w.sleeping === 2) w.pdEntries++;
      }
      budget -= cpu.cycles - c0; w.awakeCycles += cpu.cycles - c0;
    }
  };
  // Run for ms and report what the LEDs showed: digits (LEDs lit > 2 % of the time), duty of each LED.
  w.look = (ms) => {
    sample(); w.on.fill(0); w.multi = 0; const c0 = cpu.cycles;
    w.run(ms); sample();
    const total = cpu.cycles - c0, duty = Array.from(w.on, (v) => v / total), digits = [0, 0, 0, 0];
    duty.forEach((v, k) => { if (v > 0.02) digits[k >> 2] |= 1 << (k & 3); });
    return { digits, duty, lit: duty.filter((v) => v > 0.02), multi: w.multi / total, any: duty.some((v) => v > 0) };
  };
  w.button = (down) => portD.setPin(2, !down);
  w.tap = (down = 120, up = 300) => { w.button(true); w.run(down); w.button(false); w.run(up); };
  w.hold = (ms, up = 300) => { w.button(true); w.run(ms); w.button(false); w.run(up); };
  w.send = (s) => { for (const c of s) { usart.writeByte(c.charCodeAt(0)); w.run(3); } };
  w.pinsLow = () => (cpu.data[0x2b] & 0xf8) === 0 && (cpu.data[0x25] & 0x07) === 0;
  w.button(false);
  return w;
}
const eq = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);
const near = (v, t, tol) => Math.abs(v - t) <= tol;

// ---- DS3231 registers: 2026-12-23 13:59:30, status = oscillator-stopped flag + 32 kHz output on
const REGS = [0x30, 0x59, 0x13, 0x03, 0x23, 0x12, 0x26, 0, 0, 0, 0, 0, 0, 0, 0x1c, 0x88, 0, 0, 0];

console.log('--- boot, lamp test, PC window');
let w = makeWatch(REGS);
let v = w.look(380);
check(eq(v.digits, [0x3, 0xf, 0x7, 0xf]) && v.lit.length === 13, 'lamp test lights all 13 LEDs', `digits ${v.digits}`);
check(v.multi < 0.001, 'never two LEDs at once', `overlap ${(v.multi * 100).toFixed(3)} %`);
w.run(400);
check(w.tx.startsWith('R binaryWatch 1'), 'prints the ready line', JSON.stringify(w.tx));
check(near(w.usart.baudRate, 9600, 100), 'serial is 9600 baud', `${w.usart.baudRate}`);
check(near(w.twi.sclFrequency, 25000, 500), 'I2C clock is 25 kHz', `${Math.round(w.twi.sclFrequency)} Hz`);
check((w.regs[0x0f] & 0x08) === 0 && w.regs[0x0e] === 0x1c, 'RTC 32 kHz output and square wave off', `status ${w.regs[0x0f].toString(16)} control ${w.regs[0x0e].toString(16)}`);
w.tx = ''; w.send('?\n'); w.run(150);
check(w.tx.trim() === 'N 2026-12-23 13:59:30 lost=1', 'query reply', JSON.stringify(w.tx));
w.tx = ''; w.writes.length = 0; w.send('T20261223140507\n'); w.run(200);
check(w.tx.trim() === 'OK 2026-12-23 14:05:07', 'time command reply', JSON.stringify(w.tx));
check(eq(Array.from(w.regs.slice(0, 7)), [0x07, 0x05, 0x14, w.regs[3], 0x23, 0x12, 0x26]) && (w.regs[0x0f] & 0x80) === 0,
      'time command wrote the RTC and cleared the lost flag', Array.from(w.regs.slice(0, 7), (x) => x.toString(16)).join(' '));
w.tx = ''; w.send('Thello\n'); w.run(150);
check(w.tx.trim() === 'E bad command', 'bad command rejected', JSON.stringify(w.tx));
w.run(3600);
v = w.look(500);
check(!v.any && w.pinsLow(), 'after the PC window: display off, every LED pin low');
check(w.sleeping === 2, 'processor is in power-down');

console.log('--- tap: time, date, time, off');
w.tap(100, 100); v = w.look(400);
check(eq(v.digits, [1, 4, 0, 5]), 'first press shows 14:05', `digits ${v.digits}`);
check(v.lit.length === 4 && v.lit.every((d) => near(d, 0.125, 0.01)), 'four lit LEDs, each 1/8 of the time', v.lit.map((d) => d.toFixed(3)).join(' '));
check(v.multi < 0.001, 'never two LEDs at once', `overlap ${(v.multi * 100).toFixed(3)} %`);
w.tap(60, 100); v = w.look(400);
check(eq(v.digits, [2, 3, 1, 2]), 'tap shows the date 23 / 12', `digits ${v.digits}`);
w.tap(60, 100); v = w.look(400);
check(eq(v.digits, [1, 4, 0, 5]), 'tap again shows the time', `digits ${v.digits}`);
w.run(6800); v = w.look(300);
check(v.any, 'still on 7.5 s after the last press');
w.run(900); v = w.look(500);
check(!v.any && w.pinsLow(), 'off 8 s after the last press, every LED pin low');

console.log('--- hold 5 s: set hour');
w.writes.length = 0;
w.button(true); w.run(4700); v = w.look(200);
check(eq(v.digits, [1, 4, 0, 5]), 'held 4.9 s: still the time', `digits ${v.digits}`);
w.run(400); v = w.look(1000);
check(v.digits[0] === 1 && v.digits[1] === 4 && v.digits[2] === 1 && v.digits[3] === 1, 'held 5 s: hour 14 steady, both minute bottom LEDs used', `digits ${v.digits}`);
check(near(v.duty[2 * 4] / v.duty[1 * 4 + 2], 0.5, 0.12) && near(v.duty[3 * 4] / v.duty[1 * 4 + 2], 0.5, 0.12), 'the two marker LEDs take turns (each half the time)',
      `${(v.duty[8] / v.duty[6]).toFixed(2)} ${(v.duty[12] / v.duty[6]).toFixed(2)}`);
w.button(false); w.run(300);
w.tap(); w.tap(); v = w.look(600);
check(v.digits[0] === 1 && v.digits[1] === 6, 'two taps: hour 16', `digits ${v.digits}`);
check(w.writes.length === 0, 'nothing written to the RTC while setting');
w.run(7600); v = w.look(150);
check(eq(w.writes.map((x) => x.join(':')), ['2:22', '15:0']), 'saved: only the hour register (0x16) and the status flag were written', JSON.stringify(w.writes));
check(w.regs[0] === 0x07 && w.regs[1] === 0x05, 'seconds and minutes untouched');
w.run(300); v = w.look(400);
check(eq(v.digits, [1, 6, 0, 5]), 'back to the time: 16:05', `digits ${v.digits}`);
w.run(8000); v = w.look(300);
check(!v.any && w.pinsLow(), 'off again');

console.log('--- hold 5 s, hold 1.5 s: set minute');
w.writes.length = 0;
w.hold(5300); w.hold(1700); v = w.look(1000);
check(v.digits[2] === 0 && v.digits[3] === 5 && v.digits[0] === 1 && v.digits[1] === 1, 'minute 05 steady, hour bottom LEDs are the marker', `digits ${v.digits}`);
w.tap(); w.tap(); w.tap();
w.button(true); w.run(1700); w.button(false); w.run(100);
check(eq(w.writes.map((x) => x.join(':')), ['0:0', '1:8', '15:0']), 'saved: seconds zeroed, minute 08, hour not rewritten', JSON.stringify(w.writes));
w.run(400); v = w.look(400);
check(eq(v.digits, [1, 6, 0, 8]), 'shows 16:08', `digits ${v.digits}`);
w.run(8200);

console.log('--- set mode entered, nothing changed');
w.writes.length = 0; w.hold(5300); w.run(8500);
check(w.writes.length === 0, 'no RTC write');
w.run(8500); v = w.look(300); check(!v.any && w.pinsLow(), 'off');

console.log('--- stuck button');
w.writes.length = 0; w.button(true); w.run(29000); v = w.look(300);
check(v.any, 'held 29 s: still on');
w.run(1500); v = w.look(500);
check(!v.any && w.pinsLow() && w.writes.length === 0, 'held 30 s: off, nothing written');
w.button(false); w.run(200); v = w.look(800);
check(!v.any && w.pinsLow(), 'releasing it does not wake the watch');
check(w.sleeping === 2, 'and it is back in power-down');
w.tap(100, 100); v = w.look(400);
check(eq(v.digits, [1, 6, 0, 8]), 'next press shows the time', `digits ${v.digits}`);

console.log('--- very short and bouncy presses');
w.run(9000);
w.button(true); w.run(8); w.button(false); w.run(200); v = w.look(400);
check(eq(v.digits, [1, 6, 0, 8]), 'an 8 ms press still wakes it', `digits ${v.digits}`);
w.run(9000);
for (let i = 0; i < 5; i++) { w.button(true); w.run(2); w.button(false); w.run(2); }
w.button(true); w.run(120); for (let i = 0; i < 5; i++) { w.button(false); w.run(2); w.button(true); w.run(2); } w.button(false);
w.run(200); v = w.look(400);
check(eq(v.digits, [1, 6, 0, 8]), 'a bouncy wake press shows the time, not the date', `digits ${v.digits}`);

console.log('--- battery swap without a PC: warning, then button set clears it');
w = makeWatch(REGS); w.run(4500);
w.button(true); w.run(60); v = w.look(840); w.button(false);
check(eq(v.digits, [0x3, 0xf, 0x7, 0xf]), 'RTC lost power: all LEDs flash on wake', `digits ${v.digits}`);
check(near(v.duty[5] * 13, 0.5, 0.12), 'flashing, on about half the time', `${(v.duty[5] * 13).toFixed(2)}`);
w.run(300); v = w.look(400);
check(eq(v.digits, [1, 3, 5, 9]), 'then the RTC time 13:59', `digits ${v.digits}`);

console.log('--- RTC not answering');
w = makeWatch(REGS); w.twi.eventHandler.connectToSlave = () => w.twi.completeConnect(false);
w.run(1000); w.send('?\n'); w.run(200);
check(w.tx.includes('E no RTC'), 'reports no RTC to the PC', JSON.stringify(w.tx));
w.run(3500); w.button(true); w.run(60); v = w.look(840); w.button(false);
check(eq(v.digits, [0x3, 0xf, 0x7, 0xf]), 'and flashes the warning on wake', `digits ${v.digits}`);
w.run(9500); v = w.look(300); check(!v.any && w.pinsLow(), 'still goes back to sleep');

console.log(`while the display was on the CPU dozed ${(100 * w.idleCycles / (w.idleCycles + w.awakeCycles)).toFixed(0)} % of the time`);
console.log(`\n${checks} checks, ${fails} failed`);
process.exit(fails ? 1 : 0);
