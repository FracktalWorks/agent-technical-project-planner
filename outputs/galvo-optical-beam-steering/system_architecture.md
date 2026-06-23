# System Architecture — Galvo-Steered Optical Beam Steering Demonstrator

**Project:** Dynamic Beam Steering Optical Comms Demonstrator  
**Version:** 1.0 | **Date:** 2026-06-06

---

## 1. System Context (C4 Level 1)

```mermaid
C4Context
    title System Context — Galvo Optical Comms Demonstrator

    Person(operator, "Operator", "Runs alignment, monitors link quality, triggers test payload")

    System_Boundary(demo, "Galvo-OOK Demo System") {
        System(tx, "TX Node", "Galvo head + OOK modulator + red pilot laser + scan card")
        System(rx, "RX Node", "Receiver optics + photodetector + data decoder")
        System(ctrl, "Control PC / MCU", "Galvo position control, OOK TX, feedback processing")
    }

    Rel(operator, ctrl, "Commands, monitors")
    Rel(ctrl, tx, "Galvo ±10V commands + OOK data")
    Rel(tx, rx, "Modulated red/IR free-space beam")
    Rel(rx, ctrl, "RSSI / decoded data / alignment error (back-channel)")
```

---

## 2. Container Diagram (C4 Level 2)

```mermaid
C4Container
    title Container Diagram — TX and RX Nodes

    System_Boundary(tx_node, "TX Node") {
        Container(laser_src, "Laser Source", "650nm red + 1060nm IR co-axial", "OOK-modulated; red for alignment, IR for comms")
        Container(ook_mod, "OOK Modulator", "Direct laser drive (TTL/PWM) or AOM", "Converts data bits to optical pulses")
        Container(galvo_head, "2-Axis Galvo Head", "Galvo mirrors + motor drivers", "Steers beam in X and Y")
        Container(ftheta, "f-theta / Collimating Optic", "1060 nm AR-coated lens", "Collimates steered beam to far field")
        Container(scan_card, "Scan Card", "±10V DAC, position servo", "Controls galvo XY position")
    }

    System_Boundary(ctrl_sys, "Control PC / MCU") {
        Container(tx_ctrl, "TX Controller", "STM32 / Raspberry Pi", "Generates OOK data + galvo XY commands")
        Container(acq_sw, "Acquisition & Tracking SW", "Python / C firmware", "Raster scan → lock → closed-loop correction")
        Container(back_chan, "Back-Channel Interface", "USB Serial / BLE", "Receives RSSI / alignment error from RX")
    }

    System_Boundary(rx_node, "RX Node") {
        Container(rx_optic, "RX Collection Optic", "Lens or mirror, 25–75 mm aperture", "Collects incoming beam onto detector")
        Container(detector, "Photodetector", "Si PIN / APD + TIA", "Converts optical signal to current/voltage")
        Container(comparator, "Threshold Comparator + UART", "Analog comparator + MCU UART", "Recovers OOK bits, measures RSSI")
        Container(rx_ctrl, "RX Controller", "Arduino / STM32", "Decodes data, computes RSSI, sends feedback")
    }

    Rel(tx_ctrl, scan_card, "XY position setpoints (SPI/analog)")
    Rel(tx_ctrl, ook_mod, "OOK data (GPIO/TTL)")
    Rel(scan_card, galvo_head, "±10V servo drive")
    Rel(galvo_head, ftheta, "Steered beam")
    Rel(laser_src, ook_mod, "CW laser in")
    Rel(ook_mod, galvo_head, "Modulated beam")
    Rel(ftheta, rx_optic, "Free-space beam")
    Rel(rx_optic, detector, "Collected light")
    Rel(detector, comparator, "Analog signal")
    Rel(comparator, rx_ctrl, "Digital OOK bits + RSSI")
    Rel(rx_ctrl, back_chan, "Alignment error / RSSI")
    Rel(back_chan, acq_sw, "Feedback data")
    Rel(acq_sw, tx_ctrl, "Corrected XY setpoint")
```

---

## 3. TX Node — Detailed Block Diagram

```mermaid
block-beta
    columns 4
    A["Laser Source\n(650 nm red pilot\n+ 1060 nm IR)"] --> B["OOK Modulator\n(Direct drive TTL\nor AOM)"]
    B --> C["Beam Combiner /\nExpander (optional)"]
    C --> D["2-Axis Galvo Head\n(X mirror + Y mirror)"]
    D --> E["f-theta Lens\n(1060 nm, FL~100 mm)\nor collimating optic"]
    E --> F["Free-Space\nPropagation"]
    G["Scan Card\n(±10V DAC)"] --> D
    H["TX Controller MCU\n(STM32 / RPi)"] --> G
    H --> B
```

**Key TX design decisions:**

| Decision                     | Choice                                      | Rationale                                                    |
| ---------------------------- | ------------------------------------------- | ------------------------------------------------------------ |
| Laser modulation method      | Direct drive (TTL to laser enable pin)      | Simplest; adequate for <1 Mbps OOK                           |
| Galvo driver                 | Scan card with on-board PID servo           | Eliminates custom motor control; plug-and-play               |
| Wavelength for alignment     | 650 nm red pilot co-axial                   | Visible, safe, co-propagates with IR                         |
| f-theta vs. collimating lens | Collimating lens in reverse (beam expander) | Reduces far-field divergence; f-theta not required for comms |
| Aperture at TX               | ~5–10 mm beam diameter out of galvo         | Balances divergence vs. aperture fill                        |

---

## 4. RX Node — Detailed Block Diagram

The RX node uses a **compound/Fresnel focusing lens** that images the incoming collimated beam onto a **photodetector array**. The position of the focused spot on the array encodes the 2D beam-pointing error directly — eliminating the need for a raster scan during tracking and providing a continuous (ΔX, ΔY) correction vector to the galvo controller.

The **sum channel** (all array elements combined) carries the OOK data. The **differential channels** carry the position error.

```mermaid
block-beta
    columns 5
    A["Incoming Beam\n(free-space)"] --> B["Compound /\nFresnel Focusing Lens\n(images beam onto array)"]
    B --> C["Photodetector Array\n(quadrant or NxM,\nSi 650 nm / InGaAs 1060 nm)"]
    C --> D1["Multi-channel TIA\n(one per element)"]
    D1 --> E1["Sum Channel\n→ OOK Comparator\n→ UART Decoder"]
    D1 --> E2["Differential /\nCentroid Readout\n→ (ΔX, ΔY) error"]
    E1 --> F["RX MCU"]
    E2 --> F
    F --> G["Back-Channel\n(USB Serial / BLE)\n2D position error + data"]
```

**Key RX design decisions:**

| Decision | Choice | Rationale |
| --- | --- | --- |
| Detector topology | Photodetector array (quadrant or NxM) | Provides direct 2D position error; no raster scan needed during tracking |
| Focusing optic | Compound lens or Fresnel lens above array | Maps incoming beam angle to spot position on array; larger spot = larger capture range |
| TIA | Multi-channel (one per element); OPA657 or equiv. | Bandwidth >1 MHz per channel; sum channel drives OOK decode |
| Position readout | Centroid or differential (A+B)−(C+D) for quadrant | Standard quadrant detector formula; low latency on MCU |
| OOK data channel | Sum of all array elements | Total power is modulated by OOK; independent of spot position |
| Data framing | UART-like (8N1) at 9600–115200 baud | Standard; zero custom FPGA logic |

---

## 5. Closed-Loop Alignment / APT Architecture

With the detector array, the APT loop operates in two phases:

- **Acquisition:** Galvo performs a coarse raster scan until the beam falls somewhere on the array (any element fires). The array immediately reports a (ΔX, ΔY) centroid error — no peak-hunting required.
- **Tracking:** Continuous closed-loop correction using the array centroid. The loop runs at the back-channel update rate.

```mermaid
sequenceDiagram
    participant Op as Operator
    participant TX as TX Controller
    participant GV as Galvo Head
    participant FS as Free Space
    participant ARR as Detector Array
    participant BC as Back-Channel

    Op->>TX: Start acquisition
    TX->>GV: Coarse raster scan (XY sweep)
    GV->>FS: Steer beam across RX field of view
    FS->>ARR: Beam lands on array — any element illuminated
    ARR->>BC: Send centroid (ΔX, ΔY) + sum power
    BC->>TX: 2D position error vector
    TX->>GV: Correct setpoint: X += ΔX, Y += ΔY
    Note over TX,ARR: Array centroid → (0,0): link acquired
    Note over TX,ARR: Begin OOK data TX on sum channel
    loop Continuous tracking (array-driven)
        ARR->>BC: Centroid drift (ΔX, ΔY)
        BC->>TX: Position correction
        TX->>GV: Fine-adjust to null centroid error
    end
```

**Control loop parameters (target):**

| Parameter | MVP Target | Notes |
| --- | --- | --- |
| Acquisition scan rate | 10–100 Hz raster | Only until beam lands on any array element |
| Acquisition field | ±10° (full galvo range) | Coarse search; array capture angle depends on lens FL |
| Lock-on criterion | Centroid within ±1 element pitch for 100 ms | Array provides immediate positional confirmation |
| Tracking update rate | 10–50 Hz (array centroid) | Higher rate possible vs. RSSI; limited by back-channel |
| Centroid resolution | Sub-element (interpolated) | Position between elements resolved by intensity ratio |
| Position correction resolution | ~1 mrad (galvo step) | ~1 mm spot shift at 1 m |
| Back-channel latency | <100 ms (USB serial) | Non-critical for static bench demo |

---

## 6. Hardware-Software Partitioning

```mermaid
block-beta
    columns 2

    block:hw["Hardware"]:1
        H1["Galvo Head + Motors"]
        H2["Scan Card (analog servo)"]
        H3["Laser Source + OOK driver"]
        H4["f-theta / collimating optic (TX)"]
        H5["Compound / Fresnel focusing lens (RX)"]
        H6["Photodetector Array (quadrant or NxM)"]
        H7["Multi-channel TIA board"]
        H8["Sum-channel comparator (OOK)"]
    end

    block:sw["Software / Firmware"]:1
        S1["Acquisition scan pattern (Python/C)"]
        S2["OOK data framer / UART TX"]
        S3["Array centroid / differential readout"]
        S4["Tracking feedback loop (PID on ΔX, ΔY)"]
        S5["Back-channel protocol (USB serial)"]
        S6["RX UART decoder + position error reporter"]
        S7["Test harness + logging"]
    end
```

---

## 7. Interface Definitions

| Interface | Signal Type | Connector | Notes |
| --- | --- | --- | --- |
| TX MCU → Scan Card | SPI or ±10V analog | DB9 / BNC | XY position setpoints |
| TX MCU → Laser driver | TTL 3.3V GPIO | Header | OOK modulation |
| RX MCU → Back-channel PC | USB CDC Serial | USB Micro | (ΔX, ΔY) centroid + decoded OOK data |
| Detector array → Multi-ch TIA | Analog current (N channels) | PCB trace | One TIA per detector element |
| TIA outputs → Centroid logic | Analog voltage 0–3.3 V (N ch) | PCB trace | Differential / sum readout |
| Sum channel TIA → Comparator | Analog voltage 0–3.3 V | PCB trace | OOK data detection |
| Comparator → RX MCU | TTL digital | GPIO | OOK bit stream |
| Centroid ADC → RX MCU | ADC (N channels) | GPIO/SPI | Array element voltages for centroid compute |

---

## 8. Architecture Decision Records (ADR)

### ADR-001: Use Galvo Rather Than Gimbal or OPA

- **Context:** Must demonstrate dynamic beam steering for the MVP
- **Options:** Gimbal (<100 Hz), Galvo (1–10 kHz), MEMS (10–100 kHz), OPA (MHz)
- **Decision:** 2-axis galvo head
- **Rationale:** Best balance of bandwidth, aperture, cost, and driver simplicity for benchtop scale. Compatible with f-theta lens ecosystem.
- **Consequences:** Requires scan card; aperture limited to galvo clear aperture (~10 mm typical)

### ADR-002: Red Pilot Laser for Safety-Oriented Alignment

- **Context:** IR laser (1060 nm) is invisible; alignment is hazardous without visible marker
- **Decision:** Co-axial red 650 nm pilot laser
- **Rationale:** IEC 60825-1 compliance; enables safe, naked-eye alignment checks; co-propagates with IR through same optics
- **Consequences:** RX must detect both wavelengths or switch between pilot (alignment) and IR (comms)

### ADR-003: Out-of-Band USB Serial Back-Channel for MVP

- **Context:** Full reverse-optical APT doubles hardware; MVP scope is proof-of-concept
- **Decision:** USB serial (or BLE) back-channel for RX→TX feedback
- **Rationale:** Dramatically reduces HW complexity; proves closed-loop control concept; optical back-channel is Phase 2 upgrade
- **Consequences:** Not a fully optical link in MVP; acceptable for lab demonstration

### ADR-006: Photodetector Array + Focusing Lens for Position-Sensitive Feedback

- **Context:** Single-detector RSSI provides only a scalar signal; requires slow raster scan to locate beam; poor tracking bandwidth
- **Options considered:**
  - Single PIN + RSSI peak-finding (original baseline)
  - Lateral-effect photodiode (PSD) — continuous position output but nonlinear at edges
  - Quadrant photodetector (QPD) — standard in APT systems; 4-element differential
  - Custom NxM array — higher resolution, more channels
- **Decision:** Photodetector array (quadrant as MVP, NxM as upgrade) under a compound/Fresnel focusing lens
- **Rationale:** The focusing lens maps incoming beam angle to a spot position on the array. The differential readout gives a direct 2D error signal (ΔX, ΔY) with no scan required during tracking. The sum channel provides OOK data simultaneously. This is the standard approach in satellite APT systems and is directly applicable here.
- **Consequences:** Requires multi-channel TIA board (4+ channels); firmware centroid computation; lens selection must match array pitch and desired angular capture range. Adds ~1 week to WP-2 HW build.

### ADR-004: OOK NRZ at Low Rate (10–100 kbps)

- **Context:** Modulation must be simple enough for a single MCU with no FPGA
- **Decision:** OOK NRZ with UART framing
- **Rationale:** Zero additional RF/optical complexity; standard UART peripheral on any MCU; adequate for payload proof
- **Consequences:** Low throughput; no FEC; acceptable for MVP scope

### ADR-005: Single-Stage Feedback (No Coarse/Fine Split)

- **Context:** Full APT uses coarse gimbal + fine FSM; adds cost and complexity
- **Decision:** Single galvo for both coarse acquisition and fine tracking
- **Rationale:** At benchtop range (1–5 m) and low dynamics, galvo angular resolution is sufficient for both roles
- **Consequences:** Performance degrades at longer range or with vibration; coarse/fine split is Phase 2 upgrade
