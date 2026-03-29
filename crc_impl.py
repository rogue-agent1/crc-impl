#!/usr/bin/env python3
"""CRC implementation. Zero dependencies."""

def crc32(data):
    if isinstance(data, str): data = data.encode()
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1: crc = (crc >> 1) ^ 0xEDB88320
            else: crc >>= 1
    return crc ^ 0xFFFFFFFF

def crc16(data):
    if isinstance(data, str): data = data.encode()
    crc = 0xFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1: crc = (crc >> 1) ^ 0xA001
            else: crc >>= 1
    return crc

def crc8(data):
    if isinstance(data, str): data = data.encode()
    crc = 0
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 0x80: crc = ((crc << 1) ^ 0x07) & 0xFF
            else: crc = (crc << 1) & 0xFF
    return crc

def adler32(data):
    if isinstance(data, str): data = data.encode()
    a, b = 1, 0
    for byte in data:
        a = (a + byte) % 65521
        b = (b + a) % 65521
    return (b << 16) | a

if __name__ == "__main__":
    import sys
    data = " ".join(sys.argv[1:]) or "Hello"
    print(f"CRC32: {crc32(data):#010x}")
    print(f"Adler32: {adler32(data):#010x}")
