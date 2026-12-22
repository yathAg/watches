"""Tests for sync_time.py against a fake watch (no serial port needed): python test_sync_time.py"""
import datetime as dt
import sync_time as st


class FakeWatch:
    """Speaks the binaryWatch protocol: 'R ...' after a reset, then T / ? lines."""
    def __init__(self, noise=b"\x00\xff~"):
        self.out = bytearray()          # bytes waiting for the PC
        self.inbuf = bytearray()
        self.rtc = "2000-01-01 00:00:09"
        self.lost = 1
        self.noise = noise
        self.received = []
        self._rts = self._dtr = False

    dtr = property(lambda s: s._dtr, lambda s, v: setattr(s, "_dtr", v))

    @property
    def rts(self):
        return self._rts

    @rts.setter
    def rts(self, v):
        if v and not self._rts:         # rising = reset pulse: bootloader garbage, then the ready line
            self.out += self.noise + b"R binaryWatch 1\r\n"
        self._rts = v

    def reset_input_buffer(self):
        self.out.clear()

    def read(self, n):
        b = bytes(self.out[:n])
        del self.out[:n]
        return b

    def flush(self):
        pass

    def write(self, data):
        self.inbuf += data
        while b"\n" in self.inbuf:
            line, _, rest = self.inbuf.partition(b"\n")
            self.inbuf = bytearray(rest)
            text = line.decode()
            self.received.append(text)
            if text.startswith("T") and len(text) == 15 and text[1:].isdigit():
                d = text[1:]
                self.rtc = f"{d[0:4]}-{d[4:6]}-{d[6:8]} {d[8:10]}:{d[10:12]}:{d[12:14]}"
                self.lost = 0
                self.out += f"OK {self.rtc}\r\n".encode()
            elif text == "?":
                self.out += f"N {self.rtc} lost={self.lost}\r\n".encode()
            else:
                self.out += b"E bad command\r\n"


class Clock:
    """A PC clock the test moves by hand: sleep() advances it."""
    def __init__(self, start):
        self.t = start
        self.slept = []

    def now(self):
        return self.t

    def sleep(self, s):
        self.slept.append(s)
        self.t += dt.timedelta(seconds=s)


def run():
    # ready line found behind bootloader noise
    w = FakeWatch()
    st.time.sleep = lambda s: None
    st.reset_watch(w)
    assert st.wait_ready(w) == "binaryWatch 1"

    # the command names the next whole second and is sent just before it
    c = Clock(dt.datetime(2026, 12, 23, 14, 5, 6, 300000))
    target, shown = st.set_time(w, now=c.now, sleep=c.sleep)
    assert target == dt.datetime(2026, 12, 23, 14, 5, 7), target
    assert w.received[-1] == "T20261223140507", w.received
    assert shown == "2026-12-23 14:05:07"
    assert abs((target - c.now()).total_seconds() - st.SEND_LEAD_S) < 1e-6, c.slept
    assert st.command(w, "?") == "N 2026-12-23 14:05:07 lost=0"

    # too close to the second boundary: aim one second later instead of rushing
    assert st.next_second(dt.datetime(2026, 12, 23, 23, 59, 59, 900000)) == dt.datetime(2026, 12, 24, 0, 0, 1)
    assert st.next_second(dt.datetime(2026, 12, 31, 23, 59, 59, 100000)) == dt.datetime(2027, 1, 1, 0, 0, 0)

    # a watch that does not answer (simpleTime, no battery) ends with a clear message, not a hang
    class Silent(FakeWatch):
        rts = property(lambda s: False, lambda s, v: None)
    ticks = iter(range(0, 100000))
    try:
        st.wait_ready(Silent(), clock=lambda: next(ticks) * 0.01)
        raise AssertionError("expected SystemExit")
    except SystemExit as e:
        assert "No 'R ...' line" in str(e)

    # a refused command is reported
    class Refuses(FakeWatch):
        def write(self, data):
            self.out += b"E bad command\r\n"
    try:
        st.set_time(Refuses(), now=c.now, sleep=c.sleep)
        raise AssertionError("expected SystemExit")
    except SystemExit as e:
        assert "refused" in str(e)
    print("sync_time: all tests passed")


if __name__ == "__main__":
    run()
