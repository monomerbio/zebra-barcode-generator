#!/usr/bin/env python3
"""
Simple Zebra ZD620T Barcode Generator
Takes a single string input and creates a Code 128 barcode with that text below
"""

import serial
import time
import sys

def print_barcode(data):
    """Print a Code 128 barcode with the data as text below"""
    
    # Connect to printer
    try:
        ser = serial.Serial(
            port='/dev/cu.usbserial-110',
            baudrate=9600,
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=1
        )
        print(f"✅ Connected to printer")
    except Exception as e:
        print(f"❌ Failed to connect: {e}")
        return False
    
    # Label dimensions in dots (203 DPI)
    label_width = 406  # 2" * 203 DPI
    label_height = 51  # 0.25" * 203 DPI
    
    # Layout settings
    top_padding = 3
    barcode_height = 40  # Much bigger barcode
    
    # Center the barcode horizontally (Code 128 is roughly 11 dots per character + margins)
    barcode_width = len(data) * 11 + 20  # Approximate width
    barcode_x = (label_width - barcode_width) // 2
    if barcode_x < 0:
        barcode_x = 10  # Minimum margin
    
    # Center the text below the barcode (much larger font and better positioning)
    text_x = (label_width - (len(data) * 12)) // 2  # Much larger font calculation
    text_y = top_padding + barcode_height + 3  # Closer to barcode
    
    # Create ZPL command
    zpl = f"""^XA
^FO{barcode_x},{top_padding}^BCN,{barcode_height},N,N,N
^FD{data}^FS
^FO{text_x},{text_y}^A0N,20,20^FD{data}^FS
^XZ
"""
    
    try:
        # Send to printer
        ser.write(zpl.encode())
        time.sleep(0.5)
        ser.close()
        print(f"✅ Printed barcode for: {data}")
        return True
    except Exception as e:
        print(f"❌ Error printing: {e}")
        ser.close()
        return False

def main():
    """Main function"""
    if len(sys.argv) != 2:
        print("Usage: python3 simple_barcode.py <text>")
        print("Example: python3 simple_barcode.py TEST123")
        sys.exit(1)
    
    data = sys.argv[1]
    print(f"🖨️  Printing barcode for: {data}")
    print_barcode(data)

if __name__ == "__main__":
    main()
