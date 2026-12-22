"""Set the binary watch's clock from this PC, through the programming jig (binaryWatch firmware).

Opening the port resets the watch. For 3 s after a reset the watch prints "R binaryWatch ..." and takes
one command line at 9600 baud; this script waits for that line, then sends the PC's local time so that it
lands on a whole second. The battery must be in the watch, or the time is lost when it leaves the jig.

    python sync_time.py                 set the time (finds the CP2102N port by itself)
    python sync_time.py --port COM5     same, on a given port
    python sync_time.py --query         only read the watch's time
Needs pyserial (python -m pip install pyserial).
"""
import argparse
import datetime as dt
import sys
import time

BAUD = 9600
READY_TIMEOUT_S = 10.0        # reset + bootloader (about 1 s) + lamp test (0.4 s)
SEND_LEAD_S = 0.025           # the 16-character command takes 17 ms on the wire; the watch then sets the RTC
CP210X_VID = 0x10C4           # Silicon Labs


def find_port():
    from serial.tools import list_ports
    ports = list(list_ports.comports())
    cp = [p for p in ports if p.vid == CP210X_VID or "CP210" in (p.description or "")]
    if len(cp) == 1:
        return cp[0].device
    if not cp and len(ports) == 1:
        return ports[0].device
    listing = ", ".join(f"{p.device} ({p.description})" for p in ports) or "none"
    raise SystemExit(f"Could not pick the jig's port, give --port. Ports found: {listing}")


def reset_watch(ser):
    """RTS (the jig wires it to the watch's reset capacitor) high then low = one reset pulse."""
    ser.dtr = False
    ser.rts = False
    time.sleep(0.1)
    ser.reset_input_buffer()
    ser.rts = True
    ser.dtr = True


def read_line(ser, deadline, clock=time.monotonic):
    """One text line from the watch, or None at the deadline. Bytes that are not text are dropped."""
    buf = bytearray()
    while clock() < deadline:
        b = ser.read(1)
        if not b:
            continue
        if b in (b"\n", b"\r"):
            if buf:
                return buf.decode("ascii", "replace")
            continue
        if 32 <= b[0] < 127:            # reset and bootloader can put stray bytes on the line
            buf += b
    return None


def wait_ready(ser, clock=time.monotonic):
    deadline = clock() + READY_TIMEOUT_S
    while True:
        line = read_line(ser, deadline, clock)
        if line is None:
            raise SystemExit("No 'R ...' line from the watch. Check: battery in, lid locked, pads on the pins, "
                             "binaryWatch firmware loaded (simpleTime does not answer).")
        at = line.find("R binaryWatch")
        if at >= 0:
            return line[at + 2:]


def command(ser, text, clock=time.monotonic):
    ser.write((text + "\n").encode("ascii"))
    ser.flush()
    reply = read_line(ser, clock() + 2.0, clock)
    if reply is None:
        raise SystemExit(f"No reply to {text!r}")
    return reply


def next_second(now):
    """The whole second to aim for: at least 0.2 s away, so there is time to wait for it."""
    target = now.replace(microsecond=0) + dt.timedelta(seconds=1)
    if (target - now).total_seconds() < 0.2:
        target += dt.timedelta(seconds=1)
    return target


def set_time(ser, now=dt.datetime.now, sleep=time.sleep, clock=time.monotonic):
    target = next_second(now())
    wait = (target - now()).total_seconds() - SEND_LEAD_S
    if wait > 0:
        sleep(wait)
    reply = command(ser, target.strftime("T%Y%m%d%H%M%S"), clock)
    if not reply.startswith("OK "):
        raise SystemExit(f"The watch refused the time: {reply}")
    return target, reply[3:]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Set or read the binary watch's clock through the jig.")
    ap.add_argument("--port", help="serial port, e.g. COM5 (default: the CP2102N if there is exactly one)")
    ap.add_argument("--query", action="store_true", help="only read the watch's time")
    args = ap.parse_args(argv)

    import serial
    port = args.port or find_port()
    with serial.Serial(port, BAUD, timeout=0.05) as ser:
        reset_watch(ser)
        print(f"{port}: watch says '{wait_ready(ser)}'")
        if not args.query:
            target, shown = set_time(ser)
            print(f"set to   {target:%Y-%m-%d %H:%M:%S} (PC local time)")
        reply = command(ser, "?")
        print(f"watch:   {reply[2:] if reply.startswith('N ') else reply}")
        print(f"PC now:  {dt.datetime.now():%Y-%m-%d %H:%M:%S}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
