#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import serial
import time

class ArduinoDriverNode(Node): 
    def __init__(self,  ser):
        super().__init__("arduino_driver") 
        self.ser_ = ser
        self.led_on = False
        self.blink_leed_timer =  self.create_timer(1.0, self.blink_led)

    def blink_led(self):
        cmd = "led:"+ str(int(self.led_on)) + "\n"
        self.ser.write(cmd.encode("utf-8"))
        self.led_on = not self.led_on    


def main(args=None):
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
    rclpy.init(args=args)
    node = ArduinoDriverNode(ser) 
    rclpy.spin(node)
    ser.close()
    rclpy.shutdown()
