#!/usr/bin/env python3
import serial
import time

#init serial
try:
    ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=1.0)
    print("successfully connected")

    time.sleep(1)
    ser.reset_input_buffer()

except serial.SerialException:
    print("could not connect to serial.Retrying in 1 second...")
    time.sleep(1)