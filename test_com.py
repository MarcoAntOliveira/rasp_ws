#!/usr/bin/env python3
import serial
import time
time_last_cmd_send = time.time()
#init serial
while True:
    try:
        ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=1.0)
        print("successfully connected")

        time.sleep(1)
        ser.reset_input_buffer()
        break
    except serial.SerialException:
        print("could not connect to serial.Retrying in 1 second...")
        time.sleep(1)
try:
    while True:
        time.sleep(0.01)
        if ser.in_waiting > 0:
            msg = ser.readline().decode('utf-8').rstrip()
            print(msg)
        time_now = time.time()
        if time_now - time_last_cmd_send > 1.0:
            time_last_cmd_send = time_now
            ser.write("test\n".encode("utf-8"))
except KeyboardInterrupt:
    print("closing serial comunication")
    ser.close()
    print("Exit program")



