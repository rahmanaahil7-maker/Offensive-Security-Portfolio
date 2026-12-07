
# Computer Architecture

## 1. Introduction

Computer architecture describes how the internal components
of a computer system are designed and how they work together
to execute instructions and process data.

It includes the CPU, RAM, storage devices, motherboard,
input/output devices and system buses.

Understanding computer architecture is important in
cybersecurity because it helps us understand how operating
systems, applications and hardware interact.

---

## 2. Basic Components of a Computer

The main components of a computer are:

1. CPU (Central Processing Unit)
2. RAM (Random Access Memory)
3. ROM (Read Only Memory)
4. Storage Devices (HDD and SSD)
5. Motherboard
6. Input Devices
7. Output Devices
8. Power Supply Unit

---

## 3. CPU (Central Processing Unit)

The CPU is commonly known as the brain of the computer.

It executes instructions, performs calculations and
controls operations within the computer system.

### Main components of CPU

**A. ALU (Arithmetic Logic Unit)**

- Performs arithmetic operations.
- Performs logical operations.
- Examples: Addition, subtraction, AND, OR and comparison.

**B. Control Unit (CU)**

- Controls the execution of instructions.
- Directs data flow between CPU components.
- Coordinates operations with memory and other devices.

**C. Registers**

- Small and very fast storage locations inside the CPU.
- Temporarily hold instructions, addresses and data.
- Help the CPU execute instructions efficiently.

### CPU working cycle

The CPU generally follows the instruction cycle:

1. Fetch - Gets an instruction from memory.
2. Decode - Understands the instruction.
3. Execute - Performs the required operation.
4. Store - Saves the result when required.

This is commonly called the Fetch-Decode-Execute cycle.

---

## 4. RAM (Random Access Memory)

RAM is temporary, volatile memory used by a computer
while programs are running.

### Characteristics

- Stores currently used data and instructions.
- Allows fast read and write operations.
- Data is normally lost when power is turned off.
- More RAM can help a system run multiple applications.

### Example

When I open Kali Linux in VirtualBox, the virtual machine
uses a portion of my laptop's RAM.

---

## 5. ROM (Read Only Memory)

ROM is non-volatile memory used to store firmware and
other essential instructions.

### Characteristics

- Retains data without power.
- Commonly stores firmware.
- Used during the computer startup process.

### Example

Firmware stored in motherboard flash memory helps
initialize hardware when the computer starts.

---

## 6. RAM vs ROM

| RAM | ROM |
|---|---|
| Volatile memory | Non-volatile memory |
| Temporary working memory | Stores firmware or persistent instructions |
| Read and write | Read; rewriting depends on ROM technology |
| Used while programs run | Used for essential startup functions |

---

## 7. Storage Devices

Storage devices keep data even when the computer
is powered off.

### A. HDD (Hard Disk Drive)

- Uses magnetic storage.
- Contains moving mechanical parts.
- Usually cheaper per GB.
- Generally slower than SSDs.

### B. SSD (Solid State Drive)

- Uses flash memory.
- Has no moving mechanical parts.
- Generally faster than HDDs.
- Commonly used in modern laptops.

### HDD vs SSD

| HDD | SSD |
|---|---|
| Magnetic storage | Flash storage |
| Mechanical moving parts | No moving parts |
| Generally slower | Generally faster |
| Often cheaper per GB | Often more expensive per GB |

---

## 8. Motherboard

The motherboard is the main circuit board of a computer.

It connects and allows communication between components.

### Important motherboard components

- CPU socket
- RAM slots
- Storage connectors
- Chipset
- Expansion slots
- BIOS/UEFI firmware chip
- Power connectors

---

## 9. Input and Output Devices

### Input devices

Input devices send data to a computer.

Examples:
- Keyboard
- Mouse
- Microphone
- Scanner
- Webcam

### Output devices

Output devices present processed information.

Examples:
- Monitor
- Printer
- Speakers
- Projector

Some devices, such as touchscreens, can perform
both input and output functions.

---

## 10. 32-bit vs 64-bit Architecture

Computer architecture can use different instruction
set architectures and address sizes.

### 32-bit

- Uses 32-bit general-purpose registers in a 32-bit CPU mode.
- Has a smaller address space.
- Traditionally associated with a 4 GB virtual address limit
  for a 32-bit address space.

### 64-bit

- Uses 64-bit general-purpose registers in 64-bit mode.
- Supports a much larger address space.
- Common in modern computers.

### Difference

| 32-bit | 64-bit |
|---|---|
| Smaller address space | Much larger address space |
| Older systems commonly used it | Common in modern systems |
| Limited memory addressing | Supports more memory addressing |

---

## 11. BIOS and UEFI

BIOS and UEFI are firmware interfaces used during
the computer startup process.

### BIOS

- Older firmware interface.
- Initializes hardware during startup.
- Commonly uses MBR booting.

### UEFI

- Modern firmware interface.
- Supports modern boot features.
- Commonly works with GPT partitioning.
- Can support Secure Boot.

---

## 12. How Computer Components Work Together

A simplified example:

1. User opens an application.
2. The operating system loads the required program data
   from storage into RAM.
3. CPU fetches and executes instructions.
4. RAM temporarily holds working data.
5. Output is sent to the display or another device.

The exact operations depend on the application,
operating system and hardware architecture.

---

## 13. Practical Experiment

### System Information on Windows

Commands used:

in powershell:
"systeminfo"


in powershell:
"wmic cpu get name"


in powershell:
"wmic memorychip get capacity"


### What I observed

- CPU model:
- Installed RAM:
- System type:
- Operating system:
- Storage type:

Fill these details using your own laptop.

---

## 14. Cybersecurity Importance

Understanding computer architecture helps in learning:

1. Memory management and memory-related vulnerabilities.
2. Operating system internals.
3. CPU instruction execution.
4. Virtualization and virtual machines.
5. Hardware security concepts.
6. Secure boot and firmware security.
7. How applications interact with system resources.

These fundamentals are useful for learning
penetration testing and red team operations.

---

## 15. What I Learned

Write your own learning summary here.

Example:

I learned about CPU, RAM, ROM, storage devices,
motherboard components and the Fetch-Decode-Execute cycle.

I also understood the difference between 32-bit and
64-bit systems and how computer components work together.

---

## 16. Revision Questions

1. What is computer architecture?
2. What is the role of CPU?
3. What is ALU?
4. What is the function of the Control Unit?
5. What are CPU registers?
6. Explain the Fetch-Decode-Execute cycle.
7. What is the difference between RAM and ROM?
8. What is the difference between HDD and SSD?
9. What is a motherboard?
10. What is the difference between 32-bit and 64-bit systems?
11. What is BIOS?
12. What is UEFI?
13. Why is computer architecture important in cybersecurity?

---

## 17. References

- https://www.intel.com/
- https://www.amd.com/
- https://www.microsoft.com/
- https://www.khanacademy.org/computing


