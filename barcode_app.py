#!/usr/bin/env python3
"""
Simple Streamlit Barcode Generator App
For Zebra ZD620T Printer
"""

import streamlit as st
import serial
import time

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
    except Exception as e:
        st.error(f"❌ Failed to connect to printer: {e}")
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
        return True
    except Exception as e:
        st.error(f"❌ Error printing: {e}")
        ser.close()
        return False

def main():
    """Main Streamlit app"""
    
    # App title and description
    st.title("🦓 Zebra ZD620T Barcode Generator")
    st.markdown("Generate and print Code 128 barcodes on your 2\" x 0.25\" labels")
    
    # Input section
    st.header("📝 Enter Barcode Data")
    
    # Text input
    barcode_data = st.text_input(
        "Barcode Text:",
        placeholder="Enter text for barcode (e.g., TEST123)",
        help="This text will be encoded in the barcode and displayed below it"
    )
    
    # Preview section
    if barcode_data:
        st.header("👀 Preview")
        st.info(f"**Barcode Data:** {barcode_data}")
        st.info(f"**Text Below:** {barcode_data}")
        
        # Show layout info
        with st.expander("📏 Layout Details"):
            st.write(f"- **Barcode Height:** 40 dots")
            st.write(f"- **Text Font:** 20x20 dots")
            st.write(f"- **Label Size:** 2\" x 0.25\"")
            st.write(f"- **Top Padding:** 3 dots")
            st.write(f"- **Text Spacing:** 3 dots below barcode")
    
    # Print button
    st.header("🖨️ Print")
    
    if st.button("Print Barcode", type="primary", disabled=not barcode_data):
        if barcode_data:
            with st.spinner("Printing barcode..."):
                success = print_barcode(barcode_data)
                
            if success:
                st.success(f"✅ Successfully printed barcode for: {barcode_data}")
            else:
                st.error("❌ Failed to print barcode")
        else:
            st.warning("⚠️ Please enter barcode data first")
    
    # Quick examples
    st.header("💡 Quick Examples")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("TEST123"):
            st.session_state.barcode_data = "TEST123"
            st.rerun()
    
    with col2:
        if st.button("ABC123"):
            st.session_state.barcode_data = "ABC123"
            st.rerun()
    
    with col3:
        if st.button("PRODUCT1"):
            st.session_state.barcode_data = "PRODUCT1"
            st.rerun()
    
    # Set session state for examples
    if 'barcode_data' in st.session_state:
        barcode_data = st.session_state.barcode_data
        st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("**Zebra ZD620T Barcode Generator** - Optimized for 2\" x 0.25\" labels")

if __name__ == "__main__":
    main()
