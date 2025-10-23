"""
CAP-SEND Transmitter
EMI-based communication using component abuse
"""

import board
import digitalio
import time
import pwmio
import supervisor

# Configure GPIO pin for signal generation
tx_pin = board.GP0
pwm = pwmio.PWMOut(tx_pin, frequency=2000000, duty_cycle=0)  # 2MHz, start off

def send_bit(bit_value):
    """Send a single bit (0 or 1) via amplitude modulation"""
    if bit_value == 1:
        # High amplitude - full duty cycle for '1'
        pwm.duty_cycle = 65535
    else:
        # Low amplitude - reduced duty cycle for '0'
        pwm.duty_cycle = 16384
    time.sleep(0.0001)  # 100µs per bit

def send_binary_string(binary_string):
    """Send a binary string like '0101' or '0011'"""
    print(f"Transmitting: {binary_string}")
    
    # Send start sequence (3 high bits)
    for _ in range(3):
        send_bit(1)
    
    # Send the binary data
    for bit_char in binary_string:
        if bit_char == '1':
            send_bit(1)
        elif bit_char == '0':
            send_bit(0)
        else:
            print(f"Invalid character: {bit_char}")
            return False
    
    # Send stop sequence (3 low bits)
    for _ in range(3):
        send_bit(0)
    
    # Turn off signal
    pwm.duty_cycle = 0
    time.sleep(0.001)  # 1ms pause between transmissions
    return True

def main_transmitter():
    """Main transmitter loop - reads from serial and transmits"""
    print("CAP-SEND Transmitter Ready")
    print("Enter binary strings (e.g., 0101, 0011) to transmit")
    print("Type 'quit' to exit")
    
    while True:
        # Check for serial input
        if supervisor.runtime.serial_bytes_available:
            try:
                # Read input from serial
                input_data = input().strip()
                
                if input_data.lower() == 'quit':
                    print("Transmitter shutting down...")
                    pwm.duty_cycle = 0
                    break
                
                # Validate binary string
                if all(c in '01' for c in input_data) and len(input_data) > 0:
                    send_binary_string(input_data)
                    print(f"Sent: {input_data}")
                else:
                    print("Error: Please enter only 0s and 1s (e.g., 0101)")
                    
            except Exception as e:
                print(f"Error reading input: {e}")
        
        time.sleep(0.01)  # Small delay to prevent excessive CPU usage

# Run the transmitter
if __name__ == "__main__":
    main_transmitter()
