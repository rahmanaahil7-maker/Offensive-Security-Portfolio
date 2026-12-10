# Binary and Hexadecimal Number Systems

## 1. Introduction

Binary and hexadecimal number systems are fundamental concepts in computer systems, networking, and cybersecurity.

- **Binary (Base 2):** Uses 0 and 1.
- **Decimal (Base 10):** Uses digits 0–9.
- **Hexadecimal (Base 16):** Uses digits 0–9 and A–F.

These number systems are useful for understanding memory addresses, IP addresses, packet analysis, file signatures, and data representation.

## 2. Binary Number System

Binary uses only two digits: 0 and 1.

Example:

```text
Binary: 1010
```

Binary place values:

| Position | 3 | 2 | 1 | 0 |
|---|---:|---:|---:|---:|
| Value | 8 | 4 | 2 | 1 |
| Bit | 1 | 0 | 1 | 0 |

Calculation:

```text
1×8 + 0×4 + 1×2 + 0×1
= 10 (Decimal)
```

## 3. Decimal to Binary Conversion

Example: Convert 25 into binary.

```text
25 ÷ 2 = 12 remainder 1
12 ÷ 2 = 6  remainder 0
6  ÷ 2 = 3  remainder 0
3  ÷ 2 = 1  remainder 1
1  ÷ 2 = 0  remainder 1
```

Read remainders from bottom to top.

```text
25 (Decimal) = 11001 (Binary)
```

## 4. Binary to Decimal Conversion

Example:

```text
Binary: 11001
```

Calculation:

```text
1×16 + 1×8 + 0×4 + 0×2 + 1×1
= 25
```

Result: `11001₂ = 25₁₀`

## 5. Hexadecimal Number System

Hexadecimal uses 16 symbols.

| Decimal | Hexadecimal |
|---:|:---:|
| 0–9 | 0–9 |
| 10 | A |
| 11 | B |
| 12 | C |
| 13 | D |
| 14 | E |
| 15 | F |

Example:

```text
255 (Decimal) = FF (Hexadecimal)
```

## 6. Binary to Hexadecimal Conversion

Divide binary digits into groups of four, starting from the right.

Example:

```text
Binary: 11111111

1111 = F
1111 = F

Result: FF
```

## 7. Hexadecimal to Binary Conversion

Convert each hexadecimal digit into its 4-bit binary equivalent.

Example:

```text
Hexadecimal: 2F

2 = 0010
F = 1111

Result: 00101111
```

## 8. Practical Cybersecurity Applications

### A. Memory Addresses
Hexadecimal is commonly used to represent memory addresses and offsets.

### B. Network Analysis
Hexadecimal representations are useful when examining packet data in Wireshark.

### C. File Signatures
File formats often contain recognizable hexadecimal magic bytes.

Examples:

| File Type | Hex Signature |
|---|---|
| PNG | 89 50 4E 47 |
| PDF | 25 50 44 46 |
| JPEG | FF D8 FF |

### D. IP Addressing
Binary is used to understand IPv4 subnet masks, network addresses, and host calculations.

### E. Malware Analysis
Hexadecimal editors help analysts inspect raw file contents and identify suspicious byte patterns.

## 9. Linux Practical Commands

Convert decimal to binary:

```bash
echo "obase=2; 25" | bc
```

Convert decimal to hexadecimal:

```bash
printf '%X\n' 255
```

Convert hexadecimal to decimal:

```bash
printf '%d\n' 0xFF
```

View a file in hexadecimal:

```bash
xxd filename
```

View binary data:

```bash
xxd -b filename
```

## 10. Practical Exercises

1. Convert 45 from decimal to binary.
2. Convert 110101 from binary to decimal.
3. Convert 255 from decimal to hexadecimal.
4. Convert A5 from hexadecimal to binary.
5. Find the hexadecimal signature of a PNG file using `xxd`.
6. Inspect the first 16 bytes of a PDF file.

## 11. Learning Outcome

After completing this topic, I should be able to:

- Understand binary and hexadecimal representations.
- Perform number-system conversions.
- Use Linux commands for number conversion.
- Inspect raw file data using hexadecimal tools.
- Understand the role of binary and hexadecimal in networking and cybersecurity.

**Practice Environment:** Kali Linux / Linux Terminal

**Tools:** bc, printf, xxd, Wireshark, Hex Editors
