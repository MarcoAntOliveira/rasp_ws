#!/usr/bin/env python3
import serial
import time

#init serial
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=1.0)
print("successufully connected")
