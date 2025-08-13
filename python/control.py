# pip install pyserial
import serial
import sys
import time

# Per details in the E. Hayes Amazon Review
hex_behavior = {
    'on_others_off': '0',
    'on_individual': '1',
    'off': '2',
    'flash_1_sec': '4',
    'flash_fast_qrt_sec': '5',
    'flash_slow_8_sec': '6',
    'flash_slow_2_sec': '7',
}
hex_feature = {
    'none': '0',
    'red': '1',
    'amber': '2',
    'green': '4',
    'buzzer': '8',
}

# Check command line arguments
if len(sys.argv) > 3:
    com_port = sys.argv[1]
    behavior = sys.argv[2]
    item = sys.argv[3]
    delay = int(sys.argv[4]) if len(sys.argv) > 4 else 0   
else:
    print("Usage: python control.py <serial_port> <behavior> <item> <optional: delay>")
    exit(1)

# Send Command Function    
def send_command(command):
    try:
        # Send a command to the device
        print(f"Sending command: {command}")
        interface.write(command)
    except Exception as e:
        print(f"An error occurred: {e}")

# Main Logic
interface = serial.Serial(com_port, 9600)

if not interface.is_open:
    print("Failed to open the serial port.")
    exit(1)
else:
    print("Serial port opened successfully.")

# Build and execute the command
command = hex_behavior[behavior] + hex_feature[item]
send_command(bytes.fromhex(command))
time.sleep(delay)  # Optional delay