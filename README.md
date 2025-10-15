# Zebra ZD620T Barcode Generator

A simple tool for generating and printing Code 128 barcodes on Zebra ZD620T printers, optimized for small 2" x 0.25" labels.

## Features

- **Simple Command Line Tool**: Generate barcodes from terminal
- **Streamlit Web App**: User-friendly web interface
- **Optimized Layout**: Perfect for 2" x 0.25" labels
- **Code 128 Barcodes**: Industry-standard format
- **Centered Text**: Text displayed below barcode
- **USB Connection**: Direct connection via USB serial

## Quick Start

### Command Line Usage

```bash
# Print a barcode
python3 simple_barcode.py TEST123

# Print another barcode
python3 simple_barcode.py ABC123
```

### Web App Usage

```bash
# Install requirements
pip install streamlit

# Run the web app
streamlit run barcode_app.py
```

Then open your browser to http://localhost:8501

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/zebra-barcode-generator.git
   cd zebra-barcode-generator
   ```

2. **Install Python dependencies**:
   ```bash
   pip install pyserial streamlit
   ```

3. **Connect your Zebra ZD620T printer** via USB

## Hardware Requirements

- **Printer**: Zebra ZD620T
- **Labels**: 2" x 0.25" (50.8mm x 6.4mm)
- **Connection**: USB cable
- **OS**: macOS (tested), Linux, Windows

## Files

- `simple_barcode.py` - Command line barcode generator
- `barcode_app.py` - Streamlit web application
- `requirements.txt` - Python dependencies

## Layout Specifications

- **Barcode Height**: 40 dots
- **Text Font**: 20x20 dots
- **Top Padding**: 3 dots
- **Text Spacing**: 3 dots below barcode
- **Label Size**: 2" x 0.25" (406 x 51 dots at 203 DPI)

## Troubleshooting

### Connection Issues
- Ensure printer is powered on
- Check USB cable connection
- Verify device appears at `/dev/cu.usbserial-110` (macOS)
- Make sure no other application is using the printer

### Print Quality
- Clean print head if barcode is faint
- Check label alignment
- Verify label size matches 2" x 0.25"

### Web App Issues
- Install Streamlit: `pip install streamlit`
- Check port availability (default: 8501)
- Ensure Python dependencies are installed

## Examples

```bash
# Simple barcode
python3 simple_barcode.py "PRODUCT123"

# Web app
streamlit run barcode_app.py
```

## License

MIT License - feel free to use and modify as needed.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues or questions, please open an issue on GitHub.