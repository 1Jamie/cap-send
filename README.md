# CAP-SEND: EMI-Based Communication Using Component Abuse

## Project Overview

This project demonstrates an unconventional approach to wireless communication by exploiting the electromagnetic interference (EMI) generated when pushing an electrolytic capacitor beyond its intended operating range. By forcing a 47µF 10V electrolytic capacitor past its resonant frequency where it begins to behave like an inductor, we create a "send capacitor" that generates EMI signals for short-range communication between two RP2040 microcontrollers.

## ⚠️ Component Abuse Warning

This project intentionally uses components outside their designed specifications. The electrolytic capacitor is driven beyond its resonant frequency to exploit side effects (EMI generation) rather than its intended capacitive behavior. This is purely experimental and should be approached with caution.

## Circuit Diagram - Transmitter

```mermaid
graph TB
    subgraph "RP2040 Transmitter Board"
        subgraph "Power Pins"
            VCC[3.3V Power]
            GND1[Ground]
        end
        
        subgraph "GPIO Pins"
            GP0[GP0 - PWM Output]
            GND2[Ground]
        end
    end
    
    subgraph "Transmitter Circuit Components"
        R1["R1: 100Ω<br/>Current Limiting Resistor"]
        C1["C1: 47µF 10V<br/>Electrolytic Capacitor<br/>(+ terminal marked)"]
    end
    
    %% Power connections
    VCC -.->|"3.3V Power"| R1
    GND1 -.->|"Ground"| C1
    
    %% Signal connections
    GP0 -->|"PWM Signal<br/>2MHz"| R1
    R1 -->|"Current Limited<br/>Signal"| C1
    C1 -->|"Negative Terminal"| GND2
    
    %% EMI generation
    C1 -.->|"EMI Field<br/>Generated Here"| EMI_OUT["EMI Signal<br/>Transmitted"]
    
    %% Styling for better readability
    classDef powerPin fill:#4CAF50,stroke:#2E7D32,stroke-width:2px,color:#FFFFFF
    classDef gpioPin fill:#2196F3,stroke:#1565C0,stroke-width:2px,color:#FFFFFF
    classDef resistor fill:#FF9800,stroke:#E65100,stroke-width:2px,color:#FFFFFF
    classDef capacitor fill:#F44336,stroke:#C62828,stroke-width:2px,color:#FFFFFF
    classDef signal fill:#9C27B0,stroke:#6A1B9A,stroke-width:2px,color:#FFFFFF
    
    class VCC,GND1,GND2 powerPin
    class GP0 gpioPin
    class R1 resistor
    class C1 capacitor
    class EMI_OUT signal
```

### Transmitter Wiring Instructions

**RP2040 Connections:**
- **GP0** → One end of 100Ω resistor
- **3.3V** → Other end of 100Ω resistor  
- **GND** → Negative terminal of 47µF capacitor

**Component Connections:**
- **100Ω Resistor:** Connect between 3.3V and GP0
- **47µF Capacitor:** 
  - Positive terminal (+) → Connected to 100Ω resistor (at GP0 side)
  - Negative terminal (-) → Connected to GND

**Important Notes:**
- Ensure capacitor polarity is correct (+ terminal to signal, - terminal to ground)
- Keep capacitor leads short to minimize parasitic inductance
- Resistor prevents excessive current draw from RP2040

## Circuit Diagram - Receiver

```mermaid
graph TB
    subgraph "RP2040 Receiver Board"
        subgraph "Power Pins"
            VCC_RX[3.3V Power]
            GND_RX1[Ground]
        end
        
        subgraph "GPIO Pins"
            GP0_RX[GP0 - ADC Input]
            GND_RX2[Ground]
        end
    end
    
    subgraph "Receiver Circuit Components"
        D1["D1: 1N5817<br/>Schottky Diode<br/>(Cathode marked with line)"]
        R2["R2: 10kΩ<br/>Pull-down Resistor"]
        C2["C2: 1µF 10V<br/>Electrolytic Capacitor<br/>(+ terminal marked)"]
    end
    
    %% EMI signal input
    EMI_IN["EMI Signal<br/>from Transmitter"] -.->|"Detected EMI"| D1
    
    %% Signal processing
    D1 -->|"Anode"| GP0_RX
    D1 -->|"Cathode"| GND_RX1
    
    %% Filtering
    GP0_RX -->|"Filtered Signal"| C2
    C2 -->|"To Ground"| GND_RX2
    
    %% Pull-down resistor
    GP0_RX -.->|"Pull-down"| R2
    R2 -.->|"To Ground"| GND_RX2
    
    %% Power
    VCC_RX -.->|"3.3V Power"| GP0_RX
    
    %% Styling for better readability
    classDef powerPin fill:#4CAF50,stroke:#2E7D32,stroke-width:2px,color:#FFFFFF
    classDef gpioPin fill:#2196F3,stroke:#1565C0,stroke-width:2px,color:#FFFFFF
    classDef diode fill:#00BCD4,stroke:#0097A7,stroke-width:2px,color:#FFFFFF
    classDef resistor fill:#FF9800,stroke:#E65100,stroke-width:2px,color:#FFFFFF
    classDef capacitor fill:#795548,stroke:#5D4037,stroke-width:2px,color:#FFFFFF
    classDef signal fill:#9C27B0,stroke:#6A1B9A,stroke-width:2px,color:#FFFFFF
    
    class VCC_RX,GND_RX1,GND_RX2 powerPin
    class GP0_RX gpioPin
    class D1 diode
    class R2 resistor
    class C2 capacitor
    class EMI_IN signal
```

### Receiver Wiring Instructions

**RP2040 Connections:**
- **GP0** → Anode of Schottky diode + 10kΩ resistor + 1µF capacitor
- **3.3V** → Power supply (for ADC reference)
- **GND** → Cathode of diode + other end of 10kΩ resistor + other end of 1µF capacitor

**Component Connections:**
- **Schottky Diode (1N5817):**
  - Anode (unmarked end) → GP0
  - Cathode (marked with line) → GND
- **10kΩ Resistor:** Connect between GP0 and GND (pull-down)
- **1µF Electrolytic Capacitor:** 
  - Positive terminal (+) → GP0
  - Negative terminal (-) → GND

**Important Notes:**
- Diode polarity is critical - cathode (marked) goes to ground
- Electrolytic capacitor polarity is critical - + terminal to GP0, - terminal to GND
- Keep all connections short to minimize noise
- Position diode close to transmitter capacitor for better EMI detection

## Physical Layout and Assembly

### Transmitter Board Layout

```
RP2040 Transmitter Board (Top View)
┌─────────────────────────────────┐
│  [3.3V] [GP0] [GND] [GP1] ...  │ ← Pin headers
│                                 │
│  ┌─ 100Ω Resistor ─┐            │
│  │                 │            │
│  [3.3V] ───────────┴── [GP0]    │
│                                 │
│  ┌─ 47µF Cap ─┐                 │
│  │ +         - │                 │
│  │             │                 │
│  [GP0] ────────┴── [GND]        │
│                                 │
│  EMI Field radiates from cap    │
└─────────────────────────────────┘
```

### Receiver Board Layout

```
RP2040 Receiver Board (Top View)
┌─────────────────────────────────┐
│  [3.3V] [GP0] [GND] [GP1] ...  │ ← Pin headers
│                                 │
│  ┌─ 1N5817 Diode ─┐             │
│  │ Anode    Cathode│             │
│  │                 │             │
│  [GP0] ───────────┴── [GND]    │
│  │                             │
│  ├─ 10kΩ Resistor ────────────┤
│  │                             │
│  ├─ 1µF Cap + - ─────────────┤
│  │                             │
│  [GND] ────────────────────────┤
│                                 │
│  Position diode near transmitter│
└─────────────────────────────────┘
```

### Assembly Tips

**Transmitter Assembly:**
1. Mount RP2040 on breadboard or PCB
2. Connect 100Ω resistor between 3.3V and GP0 pins
3. Connect 47µF capacitor with + terminal to GP0 side of resistor
4. Connect capacitor - terminal to GND
5. Keep capacitor leads as short as possible
6. Position capacitor vertically for better EMI radiation

**Receiver Assembly:**
1. Mount RP2040 on breadboard or PCB
2. Connect Schottky diode anode to GP0
3. Connect diode cathode to GND
4. Add 10kΩ pull-down resistor between GP0 and GND
5. Add 1µF electrolytic capacitor with + terminal to GP0 and - terminal to GND
6. Position diode close to where transmitter capacitor will be
7. Keep all connections short and neat

**Critical Distances:**
- Transmitter and receiver should be 2-3 inches apart
- Capacitor and diode should be aligned for maximum coupling
- Avoid metal objects between transmitter and receiver

### Component Abuse Theory

**Electrolytic Capacitor Beyond Resonance:**
- At low frequencies, the capacitor behaves normally (capacitive reactance)
- As frequency increases, capacitive reactance decreases: Xc = 1/(2πfC)
- At the resonant frequency, the capacitor's parasitic inductance becomes significant
- Beyond resonance, the capacitor acts more like an inductor, generating significant EMI
- This EMI field can be detected and demodulated by nearby circuits

**EMI Generation Mechanism:**
1. The RP2040 generates a high-frequency square wave (typically 1-10 MHz)
2. Current limiting resistor prevents excessive current draw
3. Capacitor is driven beyond its self-resonant frequency (~1-2 MHz for 47µF)
4. Parasitic inductance dominates, creating oscillating magnetic fields
5. These fields induce voltage in nearby conductors (the receiver circuit)

### Signal Recovery

**Schottky Diode Detection:**
- Schottky diodes have low forward voltage drop (~0.3V)
- Fast switching characteristics make them ideal for RF detection
- Acts as an envelope detector, extracting the amplitude modulation
- RC filter smooths the detected signal for digital processing

## CircuitPython Implementation

### Transmitter Code

```python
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
main_transmitter()
```

### Receiver Code

```python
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
main_receiver()
```

## Hardware Requirements

### Transmitter Components
- 1x RP2040 microcontroller (Raspberry Pi Pico)
- 1x 47µF 10V electrolytic capacitor
- 1x 100Ω current limiting resistor
- Breadboard and jumper wires

### Receiver Components
- 1x RP2040 microcontroller (Raspberry Pi Pico)
- 1x Schottky diode (1N5817 or similar)
- 1x 1µF 10V electrolytic capacitor (filter)
- 1x 10kΩ resistor (filter)
- Breadboard and jumper wires

## Safety Considerations

⚠️ **Important Safety Notes:**

1. **Component Stress:** The electrolytic capacitor is operated beyond its intended specifications
2. **Heat Generation:** Extended operation may cause component heating
3. **EMI Interference:** This system may interfere with nearby electronic devices within a few feet
4. **Limited Range:** Communication is limited to 2-3 inches maximum
5. **Experimental Nature:** This is a proof-of-concept, not a production communication system

### Basic Precautions
- Keep away from sensitive electronics (computers, phones)
- Monitor component temperatures
- Consider using aluminum foil for basic shielding if needed

## Limitations

- **Very Short Range:** Effective communication limited to 2-3 inches
- **Low Data Rate:** Simple amplitude modulation limits throughput
- **Environmental Sensitivity:** Performance affected by nearby metal objects
- **Component Degradation:** Extended use may damage the electrolytic capacitor
- **No Error Correction:** No built-in error detection or correction

## Future Improvements

1. **Frequency Hopping:** Use multiple frequencies to improve reliability
2. **Error Correction:** Implement checksums or error correction codes
3. **Antenna Design:** Experiment with different capacitor orientations
4. **Signal Processing:** Implement digital filtering for better signal recovery
5. **Protocol Development:** Create a more robust communication protocol

## Educational Value

This project demonstrates:
- Understanding of component behavior beyond specifications
- EMI generation and detection principles
- Basic RF communication concepts
- Component parasitics and their exploitation
- Creative problem-solving in electronics

## License

This project is for educational and experimental purposes only. Use at your own risk.

---

*Remember: This is component abuse! We're intentionally using parts in ways they weren't designed for, which makes this both educational and potentially destructive to the components involved.*
