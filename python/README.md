# CAP-SEND Python Code

This directory contains the CircuitPython code for the CAP-SEND EMI communication system.

## Directory Structure
- `sender/` - Transmitter code
- `receiver/` - Receiver code
- `requirements.txt` - Hardware and software requirements

## Usage

### Transmitter (Sender)
1. Upload `sender/sender.py` to your RP2040 transmitter board
2. Connect hardware according to circuit diagram
3. Open serial console
4. Type binary strings (e.g., "0101", "0011") to transmit
5. Type "quit" to exit

### Receiver
1. Upload `receiver/receiver.py` to your RP2040 receiver board
2. Connect hardware according to circuit diagram
3. Open serial console
4. Wait for binary data transmission
5. Press Ctrl+C to exit

## Hardware Setup
See the main README.md for complete circuit diagrams and component lists.

## Safety
- Keep away from sensitive electronics
- Monitor component temperatures
- Consider basic shielding if needed
