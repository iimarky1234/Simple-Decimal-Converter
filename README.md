## About The Repo
A simple script written in Python to convert Decimal to Binary/Octal/Hexadeicimal

## Installation
1. Clone the repository
```sh
git clone https://github.com/iimarky1234/Simple-Decimal-Converter.git
```

## Usage
```
usage: convert [-h] [-o OPTION] decimal

This script converts decimal number to binary, octal and hexadecimal

positional arguments:
  decimal              Enter a decimal number you want to convert

options:
  -h, --help           show this help message and exit
  -o, --option OPTION  0 :"Binary", 1:"Octal", 2:"Hexadecimal
```

### To run the script
```python
python main.py <Decimal-number> -o <Option-Convert>
```

### Example
```python
python main.py 3436 -o 0
```
Output: `Binary: 110101101100`
