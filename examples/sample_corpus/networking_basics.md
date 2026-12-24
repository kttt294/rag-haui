# Technical Networking & Digital Communications Reference (Sample Corpus)

## 1. OSI Reference Model

The ISO/OSI reference model organizes network communication into **7 layers** from bottom to top:
1. **Physical Layer (Layer 1):** Transmits raw bit streams over physical media (twisted pair, coaxial cable, optical fiber) and defines electrical/optical signaling, bit encoding (NRZ, Manchester), and connectors.
2. **Data Link Layer (Layer 2):** Provides framing, medium access control (CSMA/CD, CSMA/CA, Token Passing, Master/Slave), and error detection (Parity, LRC, CRC).
3. **Network Layer (Layer 3):** Handles logical addressing (IP) and routing across interconnected networks.
4. **Transport Layer (Layer 4):** Provides end-to-end communication, flow control, and reliability (TCP) or low-latency datagrams (UDP).
5. **Session Layer (Layer 5):** Manages dialog control and session synchronization.
6. **Presentation Layer (Layer 6):** Handles data representation, encoding, compression, and encryption.
7. **Application Layer (Layer 7):** Provides network services directly to user applications (HTTP, DNS, Modbus, OPC UA).

---

## 2. Differential Serial Signaling: RS-485

**RS-485 (EIA/TIA-485-A)** is a widely adopted physical-layer standard for multi-drop industrial and embedded communication buses:
- **Signaling:** Balanced differential transmission over a twisted pair (lines A and B), providing strong immunity to common-mode electromagnetic interference (EMI).
- **Modes:** Supports **2-wire half-duplex** (bi-directional alternating on one twisted pair with termination resistors $R_T \approx 120\,\Omega$ at both ends) and **4-wire full-duplex**.
- **Unit Loads & Nodes:** Standard RS-485 supports **32 unit loads (UL)** per segment. Using $1/8\text{ UL}$ transceivers increases capacity to $32 \times 8 = 256$ nodes per segment without repeaters.
- **Distance vs. Speed:** Up to $1200\text{ m}$ at low bitrates ($\le 100\text{ kbit/s}$) and up to $10\text{ Mbit/s}$ over short cable runs ($\le 12\text{ m}$).

---

## 3. Error Detection & Framing

### 3.1 Cyclic Redundancy Check (CRC)
CRC treats a binary message $I$ of length $k$ as a polynomial $I(x)$ and divides $I(x) \cdot x^r$ modulo-2 (XOR without carries) by a generator polynomial $G(x)$ of degree $r$. The $r$-bit remainder $R$ is appended to form the transmitted frame $D = I \parallel R$.

### 3.2 Bit Stuffing (HDLC / CAN)
To prevent data payloads from mimicking frame delimiters and to guarantee clock synchronization transitions, bit stuffing inserts a complementary `0` bit after every **5 consecutive `1` bits** in the payload stream.

### 3.3 Channel Capacity Formulas
- **Nyquist noiseless channel capacity:** $C = 2 B \log_2(M)$ (bit/s), where $B$ is bandwidth (Hz) and $M$ is the number of discrete signal levels.
- **Shannon–Hartley noisy channel capacity:** $C = B \log_2(1 + \text{SNR})$ (bit/s), where $\text{SNR}$ is the linear signal-to-noise power ratio.
- **Cable propagation delay:** $T_S = \frac{l}{v}$, where signal velocity $v = \frac{c}{\sqrt{\varepsilon_r}}$ ($c \approx 3 \times 10^8\text{ m/s}$), and bit period $T_B = \frac{1}{R_b}$.
