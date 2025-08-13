# cmmungyone-5v-n1ic01
Demo code for the CMMUNGYONE 5-Volt USB Signal Alarm Lamp

"USB Programmable Software Development Three-Color Warning Light 5V Signal Alarm Lamp Machine Tool Equipment Indicator Lights with Buzzer"

On Amazon: https://www.amazon.com/Programmable-Development-Three-Color-Equipment-Indicator/dp/B0F1D2MRGP

Usage:
```
python control.py <serial_port> <behavior> <item> <optional: delay>
```

Example: Slowly flash green for 5 seconds and then turn off.
```
python control.py COM15 flash_slow_2_sec green 5
python control.py COM15 off green
```

