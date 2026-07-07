import serial
import time

# Initialize Serial Connection for Windows (Students must update COM3 to their port)
ser = serial.Serial()
ser.port = 'COM3' 
ser.baudrate = 115200
ser.dtr = False
ser.rts = False

try:
    ser.open()
    time.sleep(2) # Allow hardware initialization
    print("------------------------------------------------")
    print("WINDOWS TO ESP32 INTERFACE ACTIVE")
    print("------------------------------------------------")
    
    print("Action: Activating Hardware Indicator...")
    ser.write(b'1')
    time.sleep(2)
    
    print("Action: Deactivating Hardware Indicator...")
    ser.write(b'0')
    time.sleep(1)

except serial.SerialException as e:
    print(f"Connection Error: Ensure your COM port is correct and Arduino Serial Monitor is closed. Detail: {e}")
finally:
    if ser.is_open:
        ser.close()
    print("Session Ended.")
