"""Lend a USB serial adapter on another machine to avrdude here: TCP on localhost <-> serial port.

Runs on the machine that has the adapter (it needs pyserial, nothing is installed there). It serves one
connection, resets the watch over DTR when avrdude connects, and ends when avrdude disconnects. It listens on
127.0.0.1 only, so reach it through an SSH tunnel. From avatar, in Git Bash:

    ssh -L 7001:127.0.0.1:7001 nexus@nexus-lan "python3 - --port /dev/ttyUSB3" < serial_bridge.py
    avrdude -c arduino -p m328p -b 9600 -P net:127.0.0.1:7001 -U flash:r:watch.hex:i
"""
import argparse
import os
import select
import socket
import time

import serial


def reset_watch(ser):
    """DTR low = one reset pulse through the watch's capacitor. RTS too, for adapters that have no DTR pin."""
    ser.dtr = ser.rts = False
    time.sleep(0.1)
    ser.reset_input_buffer()
    ser.dtr = ser.rts = True


def pump(conn, ser):
    """Copy bytes both ways until the TCP side closes. Returns the byte counts (to watch, from watch)."""
    sent = got = 0
    while True:
        ready, _, _ = select.select([conn, ser.fileno()], [], [], 1.0)
        if conn in ready:
            data = conn.recv(4096)
            if not data:
                return sent, got
            ser.write(data)
            sent += len(data)
        if ser.fileno() in ready:
            data = os.read(ser.fileno(), 4096)
            conn.sendall(data)
            got += len(data)


def main():
    ap = argparse.ArgumentParser(description="Serve one avrdude connection on a serial port.")
    ap.add_argument("--port", required=True, help="serial port of the adapter")
    ap.add_argument("--baud", type=int, default=9600)
    ap.add_argument("--tcp", type=int, default=7001, help="TCP port on 127.0.0.1")
    ap.add_argument("--wait", type=float, default=60, help="seconds to wait for the connection")
    args = ap.parse_args()

    ser = serial.Serial()
    ser.port, ser.baudrate, ser.timeout, ser.exclusive = args.port, args.baud, 0, True
    ser.dtr = ser.rts = False
    ser.open()
    with ser, socket.socket() as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind(("127.0.0.1", args.tcp))
        srv.listen(1)
        srv.settimeout(args.wait)
        print(f"ready on 127.0.0.1:{args.tcp} for {args.port}", flush=True)
        conn, _ = srv.accept()
        with conn:
            conn.settimeout(None)
            conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            reset_watch(ser)
            sent, got = pump(conn, ser)
        ser.dtr = ser.rts = False
        print(f"done: {sent} bytes to the watch, {got} back", flush=True)


if __name__ == "__main__":
    main()
