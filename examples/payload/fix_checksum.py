#!/usr/bin/env python3
"""Set the last byte so the Option ROM checksum sums to 0 mod 256."""
import sys
path = sys.argv[1]
data = bytearray(open(path, "rb").read())
data[-1] = (-sum(data[:-1])) & 0xFF
open(path, "wb").write(data)
print(path, len(data), "bytes, checksum sum", sum(data) % 256)
