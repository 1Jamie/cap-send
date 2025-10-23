"""
CAP-SEND Receiver
EMI-based communication using component abuse
"""

import board
import digitalio
import time
import analogio

# Configure GPIO pin for signal reading
rx_pin = board.GP0
adc = analogio.AnalogIn(rx_pin)

def read_bit():
    """Read a single bit from the EMI signal"""
    # Sample the analog input multiple times for reliability
    samples = []
    for _ in range(20):  # Take 20 samples for better accuracy
        samples.append(adc.value)
        time.sleep(0.000005)  # 5µs between samples
    
    avg_value = sum(samples) / len(samples)
    threshold = 32768  # Mid-point of ADC range (0-65535)
    
    return 1 if avg_value > threshold else 0

def detect_start_sequence():
    """Detect the start sequence (3 high bits)"""
    high_count = 0
    for _ in range(10):  # Check up to 10 bits for start sequence
        bit = read_bit()
        if bit == 1:
            high_count += 1
            if high_count >= 3:
                return True
        else:
            high_count = 0
        time.sleep(0.0001)
    return False

def receive_binary_string():
    """Receive a complete binary string"""
    # Wait for start sequence
    if not detect_start_sequence():
        return None
    
    # Skip the start sequence bits (we already detected them)
    for _ in range(3):
        read_bit()
        time.sleep(0.0001)
    
    # Read the actual data bits
    received_bits = []
    bit_count = 0
    max_bits = 32  # Maximum bits to prevent infinite loops
    
    while bit_count < max_bits:
        bit = read_bit()
        received_bits.append(str(bit))
        bit_count += 1
        time.sleep(0.0001)
        
        # Check for stop sequence (3 consecutive low bits)
        if len(received_bits) >= 3:
            if received_bits[-3:] == ['0', '0', '0']:
                # Remove the stop sequence bits
                received_bits = received_bits[:-3]
                break
    
    if received_bits:
        return ''.join(received_bits)
    return None

def main_receiver():
    """Main receiver loop - receives binary data and prints to serial"""
    print("CAP-SEND Receiver Ready")
    print("Waiting for binary data transmission...")
    print("Press Ctrl+C to exit")
    
    try:
        while True:
            binary_data = receive_binary_string()
            if binary_data:
                print(f"Received binary data: {binary_data}")
                print(f"Length: {len(binary_data)} bits")
                
                # Optional: Convert to decimal for display
                try:
                    decimal_value = int(binary_data, 2)
                    print(f"Decimal value: {decimal_value}")
                except:
                    pass
                
                print("-" * 30)  # Separator line
            
            time.sleep(0.01)  # Small delay to prevent excessive CPU usage
            
    except KeyboardInterrupt:
        print("\nReceiver shutting down...")

# Run the receiver
if __name__ == "__main__":
    main_receiver()
