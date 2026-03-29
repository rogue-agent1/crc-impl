from crc_impl import crc32, crc16, crc8, adler32
# Known CRC32 values
assert crc32(b"") == 0
assert crc32("123456789") == 0xCBF43926
c1 = crc32("Hello"); c2 = crc32("Hello")
assert c1 == c2  # deterministic
assert crc32("Hello") != crc32("World")
assert 0 <= crc16("test") <= 0xFFFF
assert 0 <= crc8("test") <= 0xFF
a = adler32("Wikipedia")
assert a == 0x11E60398
print("crc_impl tests passed")
