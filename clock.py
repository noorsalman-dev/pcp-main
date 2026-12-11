from ds3231 import *
from machine import I2C
from lcd_api import LcdApi
from i2c_lcd import I2cLcd
from time import sleep

I2C_ADDR = 0x27
totalRows = 2
totalColumns = 16

i2c = I2C(0, sda=machine.Pin(0), scl=machine.Pin(1), freq=400000)
lcd = I2cLcd(i2c, I2C_ADDR, totalRows, totalColumns)

ds = DS3231(i2c)

ds.set_time()

while True:
    time_data = ds.get_time()

    year = time_data[0]
    month = time_data[1]
    day = time_data[2]
    hour = time_data[3]
    minute = time_data[4]
    second = time_data[5]

    date_str = "{:02d}/{:02d}/{:04d}".format(month, day, year)
    time_str = "{:02d}:{:02d}:{:02d}".format(hour, minute, second)

    lcd.putstr("Date={}\nTime={}".format(date_str, time_str))
    
    sleep(1)
    lcd.clear()
