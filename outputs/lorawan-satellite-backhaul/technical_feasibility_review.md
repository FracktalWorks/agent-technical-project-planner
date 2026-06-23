# Technical Feasibility Review: LoRa Mesh Network Backhaul via High-Altitude Balloons and Satellites

**Date:** 2026-06-22
**Status:** Prior Art & Technology Landscape Review
**Project Slug:** `lorawan-satellite-backhaul`

---

## Executive Summary

This review evaluates the technical feasibility of backhauling data from a LoRa-based IoT sensor mesh network deployed in a disconnected field (no cellular coverage) to the internet via high-altitude balloons (HAB) as a demonstrator, with eventual migration to satellite-based relay. Two core technical challenges are addressed: (1) the **hub-to-relay link** — how the central LoRa hub transmits aggregated sensor data to an overhead HAB or LEO satellite, and (2) the **relay-to-internet backhaul** — how the relay platform (HAB or satellite) gets that data to the internet, comparing third-party services against building a sovereign backhaul.

**Finding:** Multiple commercially mature and emerging technology pathways exist for both segments. For the hub-to-relay link, the recommended approach is a phased strategy: (1) demonstrate with COTS satellite IoT modems on a HAB, (2) evolve to a custom SDR-based payload for both HAB and eventual CubeSat deployment. For the relay-to-internet backhaul, a hybrid approach is recommended: use third-party GSaaS or satellite modems for early HAB demonstrators, then transition to a sovereign ground station network as the satellite program matures. This provides early validation while building toward a fully independent, optimized solution.

---

## 1. Problem Architecture

The system has three distinct communication segments:

| Segment | Technology | Status |
|---------|-----------|--------|
| **Sensor to Hub** | LoRa / LoRaWAN (Sub-GHz ISM) | Well-established, mature |
| **Hub to HAB/Satellite** | **Core R&D question #1** | Evaluated in Section 2 |
| **HAB/Sat to Internet** | **Core R&D question #2** | Evaluated in Section 4 — third-party vs. sovereign backhaul |

```mermaid
graph LR
    subgraph "Disconnected Field"
        S1[LoRa Sensor 1] --> HUB[Central LoRa Hub]
        S2[LoRa Sensor 2] --> HUB
        S3[LoRa Sensor N] --> HUB
    end
    subgraph "Relay Layer"
        HAB[High-Altitude Balloon Demonstrator]
        SAT[LEO Satellite Target Platform]
    end
    subgraph "Internet"
        GS[Ground Station]
        CLOUD[Cloud / Data Server]
    end
    HUB -- "Hub-to-Relay Link: Technology TBD" --> HAB
    HUB -- "Hub-to-Relay Link: Technology TBD" --> SAT
    HAB -- "Backhaul to Internet" --> GS
    SAT -- "Backhaul to Internet" --> GS
    GS --> CLOUD
```

---

## 2. Technology Landscape: Hub-to-Relay Link

Six distinct technology pathways were identified for the hub-to-relay link:

```mermaid
graph TD
    HUB_LINK[Hub-to-Relay Link Technologies]
    HUB_LINK --> A[Path A: Direct LoRaWAN-to-Satellite LR-FHSS]
    HUB_LINK --> B[Path B: Commercial Satellite IoT Modems]
    HUB_LINK --> C[Path C: Custom SDR-Based Link]
    HUB_LINK --> D[Path D: 3GPP NTN NB-IoT]
    HUB_LINK --> E[Path E: Amateur UHF/VHF Experimental]
    HUB_LINK --> F[Path F: Store-and-Forward DTN]
    A --> A1[Lacuna Space, EchoStar Mobile, Plan-S]
    B --> B1[Iridium SBD/IMT/Certus]
    B --> B2[Globalstar, Viasat IoT Nano/Pro]
    C --> C1[SDR on HAB + same SDR on CubeSat]
    D --> D1[Iridium NTN Direct 2026, Skylo, APAL Hestia]
    E --> E1[UHF/VHF CubeSat radio, AX.25]
    F --> F1[NASA ION, Bundle Protocol RFC 4838]
```

---

### Path A: Direct LoRaWAN-to-Satellite (LR-FHSS)

**How it works:** The LoRa Alliance extended LoRaWAN with LR-FHSS (Long Range - Frequency Hopping Spread Spectrum) for satellite connectivity. The hub transmits LoRaWAN packets directly to a satellite carrying an SDR-based LoRa gateway payload.

**Key Players:**
- **Lacuna Space** - First to demonstrate commercial LoRaWAN satellite IoT; LEO with SDR payloads; store-and-forward; dual-band (sub-GHz & S-Band); provides Quick Start Kit for developers
- **EchoStar Mobile** - GEO satellite LoRaWAN; real-time two-way; S-Band; strong link budget allows compact antennas; dual-mode (S-Band + terrestrial)
- **Plan-S (Turkey)** - LEO constellation; Connecta IoT Network; LoRaWAN-compliant; both direct-to-satellite and terminal-satellite modes; aims to reduce revisit times

**Advantages:** Native LoRaWAN compatibility; no protocol translation at hub; uses same sub-GHz ISM bands; COTS modules available; architecturally elegant
**Limitations:** Constellations still building out; store-and-forward latency; dependent on third-party operators
**Relevance:** HIGH - Most elegant solution. HAB can fly same LoRa gateway payload you would put on a satellite.

---

### Path B: Commercial Satellite IoT Modems at Hub

**How it works:** The LoRa hub aggregates sensor data and transmits via a commercial satellite modem (Iridium, Globalstar, Viasat) to existing constellations.

| Provider | Service | Payload | Latency | Coverage | Cost |
|----------|---------|---------|---------|----------|------|
| **Iridium SBD** | Short Burst Data | 340B up / 270B down | Avg ~3 min | 100% global (incl. polar) | ~USD 15/mo line + USD 0.15/msg |
| **Iridium IMT** | Messaging Transport | 100KB per msg | ~3 min | 100% global | Higher per-byte |
| **Iridium Certus 100** | IP-based | 22/88 Kbps | Low | 100% global | Higher power & cost |
| **Globalstar** | Simplex/Duplex | Variable | ~30 min intervals | Americas, Europe, Africa, China | Moderate |
| **Viasat IoT Nano** | Message-based | 6.4KB up / 10KB down | GEO latency | +/-70 degrees latitude | Competitive |
| **Viasat IoT Pro** | IP-based (BGAN M2M) | Higher throughput | GEO latency | +/-70 degrees latitude | Higher |

**Real-world benchmark (nootropic design, 2022 - Swarm vs Iridium):**

| Metric | Swarm (175 LEO sats, now sunset) | Iridium SBD (66 LEO sats) |
|--------|----------------------------------|---------------------------|
| Avg uplink time | 32 min 47 sec | 3 min 11 sec |
| Avg downlink time | 7 min 31 sec | 12 sec |
| Avg total delivery | 39 min 44 sec | 3 min 22 sec |
| Hardware cost | ~USD 150 | ~USD 267 + USD 70 antenna |
| Annual service (750 msg/mo) | USD 60 | ~USD 1,530 |

> Note: Swarm (SpaceX) was sunset at end of 2024 in favor of Starlink D2C. No longer viable.

**Advantages:** Proven, decades of flight heritage; global Iridium coverage; easy Arduino/library integration; no need to build own satellite
**Limitations:** Recurring costs at scale; SBD payload limited to 340 bytes; does NOT develop your own satellite payload
**Relevance:** HIGH for early prototyping. HAB can carry Iridium modem for its own backhaul. But this path does not help develop your own satellite payload.

---

### Path C: Custom SDR-Based Communication Link

**How it works:** Both hub and HAB/satellite carry Software-Defined Radios implementing a custom or standard waveform. The HAB demonstrator SDR hardware directly evolves into the satellite payload.

**Hardware options:**
- **Hub/Ground:** PlutoSDR, LimeSDR, HackRF, Ettus USRP, or custom PCB
- **HAB payload:** Compact SDR (YTTEK SDRspace, Alen Space)
- **CubeSat payload:** Space-qualified SDR (Alen Space, ISISpace, FOSSA)
- **Frequency bands:** UHF (430-440 MHz amateur), S-Band (2-2.3 GHz), L-Band (1-2 GHz)

**Key SDR Products:**
- **YTTEK SDRspace** - Compact LEO CubeSat SDR, 5W TX, 720 Mbps, targeting 2027
- **Alen Space GS-Kit** - UHF/VHF/S-Band ground station kit
- **ISISPACE Full Ground Station Kit** - VHF/UHF/S-band with steerable antenna
- **FOSSA Ground Station** - Multi-band UHF/S-band with tracking
- **Remos Space** - Software-defined UHF/VHF/S/L-Band ground stations

**Advantages:** Maximum flexibility; same hardware for HAB and satellite; sovereign capability; can optimize for your exact requirements
**Limitations:** Higher development complexity; RF engineering expertise needed; spectrum licensing for satellite TX; space qualification needed
**Relevance:** HIGHEST - This IS the path to your own satellite payload. HAB is the ideal test platform before launch.

---

### Path D: 3GPP NTN (Non-Terrestrial Network)

**How it works:** 3GPP Release 17+ defines standards for NB-IoT and LTE-M devices to communicate directly with satellites carrying an eNodeB/gNodeB.

**Key developments:**
- **3GPP Rel-17 (2022):** NTN foundations for NB-IoT over satellite
- **3GPP Rel-19:** Full gNodeB on satellite
- **Iridium NTN Direct** (2026): First global 3GPP NB-IoT satellite service
- **Skylo:** NTN service via GEO satellites; already commercial
- **APAL Hestia A2:** LoRaWAN gateway using 3GPP NTN via Skylo for backhaul (commercial product)

**Advantages:** Standards-based; broad chipset ecosystem (Qualcomm, Nordic, Sony); hybrid terrestrial+satellite roaming; designed for LPWAN
**Limitations:** Newer ecosystem; NTN-capable modem needed at hub; complex stack for custom satellite payload
**Relevance:** MEDIUM-HIGH for future-proofing. Complex to implement on your own satellite vs simpler custom waveform.

---

### Path E: Amateur UHF/VHF Experimental

**How it works:** Use amateur radio bands (UHF 430-440 MHz, VHF 144-146 MHz) for hub-to-satellite. Traditional approach for university CubeSats.

**Characteristics:** Well-understood; long CubeSat heritage; COTS ground stations; DIY possible for ~USD 2,000-5,000; data rates typically 1.2-9.6 kbps (AX.25) up to 100+ kbps with modern modulations

**Advantages:** Low barrier to entry; large open-source community (GNU Radio, gr-satellites); no spectrum licensing cost
**Limitations:** Amateur service prohibits commercial use and encryption; very low data rates; not viable for operational deployment
**Relevance:** MEDIUM for initial HAB experimentation only. Not for operational use.

---

### Path F: Delay-Tolerant Networking (DTN)

**How it works:** DTN (RFC 4838, Bundle Protocol) is designed for networks with intermittent connectivity. Data is stored at each node until the next hop becomes available. NASA-developed for interplanetary communication; now adapted for IoT-over-satellite.

**Key implementations:**
- **NASA ION** - Reference DTN implementation for space
- **d3tn.com** - Demonstrated LoRa + DTN for disconnected IoT
- **FloatingBlue (MDPI 2024)** - DTN-enabled IoT for remote areas using data mules and LPWAN
- **IoT-NTN Store-and-Forward (UPC, 2024)** - Multi-LEO satellite S&F architecture

**Architecture:** `Sensor -> LoRa -> Hub [Store] -> [Sat pass] -> Sat [Store] -> [GS pass] -> Internet`

**Relevance:** HIGH. DTN is architecturally ideal. Should be the networking layer regardless of physical link choice.

---

## 3. Comparative Analysis

| Pathway | Maturity | Hub HW Cost | Recurring Cost | Data Rate | Latency | Satellite Path | Customizability |
|---------|----------|-------------|---------------|-----------|---------|---------------|-----------------|
| A: Direct LoRaWAN-Sat | Early commercial | USD 200-500 | Per operator | LoRa rates | Variable (pass-based) | Direct (same protocol) | Low-Med |
| B: Iridium SBD | Very mature | USD 300-500 | USD 15/mo + 0.15/msg | 340B/msg | ~3 min avg | Different path | Low |
| B: Iridium IMT | Mature | USD 500-1,000 | Higher | 100KB/msg | ~3 min avg | Different path | Low |
| B: Viasat IoT Nano | Mature | USD 500-1,000 | Competitive | 6.4KB/msg | GEO (~250ms) | Different path | Low |
| C: Custom SDR | Early stage (for you) | USD 2,000-10,000 | USD 0 (own GS) | As designed | As designed | Direct transfer | Maximum |
| D: 3GPP NTN | Emerging | USD 200-500 | TBD | NB-IoT rates | Variable | Complex stack | Medium |
| E: Amateur UHF/VHF | Mature | USD 2,000-5,000 | USD 0 | Low (kbps) | Pass-based | Direct (experimental) | High |

---

## 4. Relay-to-Internet Backhaul Architecture

This section analyzes how the relay platform — whether a HAB or satellite — gets aggregated sensor data to the internet. This is the **second critical R&D question** and is architecturally distinct from the hub-to-relay link. Two fundamental approaches exist: (A) use existing third-party backhaul infrastructure, or (B) build a sovereign backhaul system.

### 4.1 Architecture Overview

```mermaid
graph TD
    RELAY[HAB or Satellite Relay]
    RELAY --> THIRD[Third-Party Backhaul]
    RELAY --> SOVEREIGN[Sovereign Backhaul]
    
    subgraph "Third-Party Options"
        THIRD --> SAT_MODEM[Satellite Modem on Relay<br/>Iridium / Globalstar / Viasat]
        THIRD --> GSaaS[Ground-Station-as-a-Service<br/>AWS / KSAT / Leaf Space / RBC]
        THIRD --> RELAY_NET[Commercial Relay Network<br/>Inmarsat / TDRSS]
    end
    
    subgraph "Sovereign Options"
        SOVEREIGN --> OWN_GS[Own Ground Station<br/>UHF / S-Band / X-Band]
        SOVEREIGN --> OWN_NET[Own Ground Station Network<br/>Multiple sites for lower latency]
        SOVEREIGN --> OPTICAL[Optical / Laser Downlink<br/>Future-proof, high bandwidth]
    end
    
    THIRD --> INTERNET[Internet / Cloud]
    SOVEREIGN --> INTERNET
```

### 4.2 Option A: Third-Party Backhaul Services

#### 4.2.1 Satellite Modem on the Relay Platform

The simplest approach: equip the HAB or satellite with a commercial satellite modem that connects to an existing constellation. This is the same technology discussed for the hub in Path B (Section 2.2), but now placed on the relay rather than the hub.

**How it works for HAB:** The HAB carries a LoRa gateway to receive hub data, plus an Iridium/Globalstar/Viasat modem to backhaul to the internet. This uses the same commercial satellite network for both the relay's own telemetry and the payload data.

**How it works for satellite:** A CubeSat carries an Iridium 9600-series transceiver as a secondary payload. Data received from ground hubs via the primary SDR payload is forwarded through the Iridium network to the internet. This is a proven architecture — Iridium transceivers have flight heritage on multiple CubeSats and are listed in NASA's State-of-the-Art Small Spacecraft Technology report as TRL 9.

| Provider | Modem | Payload | Latency | Cost | Satellite Heritage |
|----------|-------|---------|---------|------|-------------------|
| **Iridium SBD** | 9603N | 340B up / 270B down | ~3 min avg | ~$15/mo + $0.15/msg | TRL 9, multiple missions |
| **Iridium Certus 100** | 9770 | 22/88 Kbps IP | Low | Higher | Emerging for small sats |
| **Globalstar** | STX3 | Variable | ~30 min intervals | Moderate | Some small sat heritage |
| **Viasat IoT Nano** | IoT Nano terminal | 6.4KB up / 10KB down | GEO latency | Competitive | Limited small sat |

**Advantages:**
- Immediate, proven solution — no ground infrastructure needed
- Iridium has 100% global coverage including polar orbits
- Low SWaP (Size, Weight, and Power) — suitable for CubeSats
- No spectrum licensing or regulatory complexity for ground stations
- Data delivered to your cloud endpoint via API/webhook

**Limitations:**
- Recurring airtime costs scale with data volume; can become expensive for sensor aggregates
- Iridium SBD limited to 340 bytes per message — requires aggressive data compression/packing
- Not sovereign — data transits through third-party network and ground stations
- Does not develop your own ground segment capability
- For satellite: Iridium modem adds cost, mass, and power to the CubeSat bus

**Best for:** Phase 1 HAB demonstrations; backup/emergency link on operational satellites; low-data-rate missions where sovereignty is not required.

#### 4.2.2 Ground-Station-as-a-Service (GSaaS)

Instead of putting a satellite modem on the relay, use a commercial ground station network to receive the relay's direct downlink. The relay (HAB or satellite) transmits on standard space-to-Earth frequencies (S-band, X-band), and a network of globally distributed ground stations receives the data and delivers it via the internet.

**How it works:** The relay platform carries a standard space-grade transmitter (S-band for TT&C, X-band or S-band for payload data). When the relay passes over any ground station in the GSaaS network, data is downlinked, routed through the provider's cloud infrastructure, and delivered to your servers.

**Key GSaaS Providers (2026):**

| Provider | Stations | Bands Supported | Antenna Size | Pricing Model | Notable |
|----------|----------|----------------|-------------|---------------|--------|
| **AWS Ground Station** | 12+ global locations | S-band UL/DL, X-band DL | 5.4m | Per-minute, pay-as-you-go | Direct integration with AWS cloud (S3, EC2, SageMaker) |
| **KSAT / KSATLITE** | 100+ antennas, 15+ sites | S/X/Ka-band, VHF/UHF | 3.7m (KSATLITE) | Per-pass subscription | Polar stations = 100% pass availability for polar orbits; 1.5M+ passes in 2023 |
| **Leaf Space** | 20+ sites globally | UHF, S/X/Ka-band | 3.7-3.9m | Per-pass subscription | Proprietary scheduling; API-driven; supports LEOP |
| **RBC Signals** | 90+ antennas, 60+ locations | VHF/UHF/S/C/X/Ku/Ka | 24-33m (partner) | Per-pass/minute/GB | "Sharing economy" model; owns ~30% of stations |
| **ATLAS Space Operations** | 34 stations, 51 antennas | S/X-band, VHF/UHF | 3.0-9.3m | Per-pass subscription | Freedom™ software platform; AWS cloud-based |
| **Viasat RTE** | 10+ global sites | S/X/Ka-band, L-band | 5.4-9.1m | Per-pass subscription | Real-Time Earth network; NASA NSN contract |
| **SSC Infinity** | Multiple global sites | S/X-band | 5m and smaller | Per-pass subscription | Designed for small sat constellations |
| **Infostellar** | 52 antennas (31 active) | VHF/UHF/S/X/Ka-band | Various | Aggregator marketplace | StellarStation platform; aggregator model |

**AWS Ground Station pricing example:**
- Per-minute pricing for antenna access time
- No long-term commitments; schedule up to 15 minutes before pass
- Data automatically lands in your AWS S3 bucket
- Can save up to 80% vs. building your own ground station (AWS claim)

**Advantages:**
- No ground infrastructure to build, maintain, or staff
- Global coverage through multi-site networks reduces data latency
- Professional 24/7 operations with guaranteed SLAs
- Handles regulatory compliance (spectrum licensing, site clearance)
- Scales from single satellite to constellations
- Direct cloud integration (AWS, Azure)

**Limitations:**
- Recurring operational costs; can exceed build-your-own costs for long-duration missions (>3-5 years)
- Less control over scheduling priority (shared infrastructure)
- Dependent on provider's geographic coverage matching your orbit
- Data transits through third-party infrastructure
- Per-pass costs can accumulate with high data volumes

**Best for:** Phase 2-3 satellite operations; missions needing global downlink coverage without building own network; teams without ground segment expertise.

#### 4.2.3 Commercial Space Relay Networks

An alternative architecture: the relay satellite communicates with a GEO relay satellite (rather than direct-to-Earth), which then downlinks to a ground station. This is the model used by NASA's TDRSS (Tracking and Data Relay Satellite System).

**Key options:**
- **Viasat HaloNet:** L-band TT&C for LEO spacecraft via Viasat's GEO constellation; continuous or on-demand connectivity
- **Inmarsat:** GEO relay for LEO satellites; established maritime/aeronautical heritage
- **Iridium (as relay):** The Iridium constellation itself can act as a space relay — LEO satellites carry an Iridium transceiver; inter-satellite links route data through the constellation

**Relevance:** MODERATE. Space relay is typically more expensive than DTE and offers lower data rates (Iridium is 9.6 kbps for relay). However, it provides near-continuous coverage, which is valuable for TT&C during LEOP and anomaly resolution. For IoT sensor backhaul specifically, DTE ground stations or GSaaS are more cost-effective.

### 4.3 Option B: Sovereign Backhaul (Build Your Own)

Building your own ground station (or network of stations) gives full control over the backhaul path — data never touches third-party infrastructure. This is the path to a truly sovereign system.

#### 4.3.1 Single Ground Station — DIY Approach

A single ground station can be built for UHF/VHF operations at relatively low cost, or for S/X-band at higher cost. This is the traditional approach for university CubeSat programs.

**Frequency Band Trade-offs:**

| Band | Frequency | Data Rate | Antenna Size | DIY Cost | Pros | Cons |
|------|-----------|-----------|-------------|----------|------|------|
| **VHF** | 144-146 MHz | 1.2-9.6 kbps | Yagi (~2m) | $1,000-3,000 | Lowest cost; simple | Very low data rate; amateur restrictions |
| **UHF** | 430-440 MHz | 9.6-115 kbps | Yagi (~1m) or small dish | $2,000-5,000 | Good CubeSat heritage; moderate cost | Amateur band restrictions; no encryption |
| **S-Band** | 2.2-2.3 GHz | 1-100+ Mbps | 1.5-3.7m dish | $15,000-50,000 | Good data rate; commercial band available | Higher cost; larger antenna; tracking needed |
| **X-Band** | 8.0-8.5 GHz | 10-500+ Mbps | 3.0-5.4m dish | $50,000-250,000 | High data rate; standard for EO missions | Expensive; precise pointing; weather-sensitive |
| **Ka-Band** | 25.5-27 GHz | 100 Mbps-3.5 Gbps | 2.4-7.3m dish | $100,000-500,000+ | Very high data rate | Very expensive; rain fade; complex licensing |

**Typical DIY UHF Ground Station Components:**
- Yagi antenna (UHF, ~16 dBi gain) or small parabolic dish
- Low-Noise Amplifier (LNA) and band-pass filters
- Software-Defined Radio (RTL-SDR, USRP, or PlutoSDR)
- Azimuth/Elevation rotor with controller (Yaesu G-5500 or similar)
- Computer running satellite tracking software (Gpredict, SatNOGS, or custom)
- GNU Radio or custom software for demodulation/decoding
- Optional: radome for weather protection

**Complete Turnkey Ground Station Kits (COTS):**

| Product | Manufacturer | Bands | Antenna | Approx. Cost | Notes |
|---------|-------------|-------|---------|-------------|-------|
| **GAUSS Ground Station** | GAUSS Srl | UHF/VHF/S-band | Yagi + 1.5m dish | $15,000-30,000 | Turnkey; software included; auto-tracking |
| **ISISPACE Ground Station** | ISISPACE | UHF/VHF/S-band | Yagi + dish | $20,000-40,000 | SDR-based; CCSDS compatible; compact rack |
| **Alén Space GS-Kit** | Alén Space | UHF/VHF/S-band (RX) | Multi-band | $15,000-35,000 | Designed for LEO small sats; tracking system |
| **Remos Expedite GS** | Remos Space | UHF/VHF/S/L-band | Multi-band | $20,000-50,000 | Integrated software modem; mission scheduling |
| **SatNOGS** | Libre Space (Open Source) | UHF/VHF | User-built | $500-3,000 (materials) | Open-source; community network; DIY |
| **NanoGround** | GomSpace | S/X-band | 2.4-3.7m dish | $30,000-80,000 | Integrated with KSAT; CCSDS; IP networking |

**DIY Ground Station Key Considerations:**

1. **Location matters critically.** A single ground station provides only 3-8 passes per day for a typical polar LEO satellite, each lasting 5-15 minutes. A polar-located station gives up to 15 passes/day for polar-orbit satellites. Equatorial stations give fewer but more consistent passes.

2. **Regulatory burden.** You must obtain:
   - Site clearance from local authorities
   - Frequency license from national regulator (FCC in US, NTIA for government)
   - ITU coordination for satellite transmit frequencies
   - This process can take 6-18 months

3. **Maintenance.** Ground stations have mechanical elements (rotors, bearings) requiring regular servicing. Weather protection (radome) is strongly recommended.

4. **Staffing.** Unless fully automated, ground stations need operators for pass scheduling, anomaly response, and maintenance.

#### 4.3.2 Multi-Station Ground Network (Sovereign)

For lower latency and higher data throughput, deploy 3-5 ground stations at strategic locations. This is the model used by commercial operators who have outgrown GSaaS.

**Optimal locations for polar LEO coverage:**
- High Arctic (Svalbard, Norway; Fairbanks, Alaska) — maximum passes for polar orbits
- Mid-latitude (central Europe, central US, Chile) — good coverage
- Equatorial (Ecuador, Singapore, Ghana) — consistent passes for all orbit types
- High Antarctic (TrollSat, McMurdo) — completes polar coverage

**Multi-station network costs (ROM):**
- 3 stations (UHF/S-band): $100,000-300,000 Capex + $30,000-80,000/year Opex
- 5 stations (S/X-band): $300,000-800,000 Capex + $80,000-200,000/year Opex

#### 4.3.3 Optical (Laser) Downlink — Future Option

Free Space Optical (FSO) communications use lasers instead of RF, offering 10-100x higher data rates. This is the emerging frontier for satellite downlink.

**Current state (2026):**
- NASA's LCRD demonstrated operational optical relay
- Cailabs TILBA-OGS: commercial optical ground stations; 10+ Gbps; $67M fundraising in 2025; scaling to 50 OGS/year by 2027
- KSAT Nemea OGS: first commercial optical ground station; operational since 2022
- SDA-compliant optical terminals now available (WORK Microwave, Cailabs)
- Suitable for CubeSats: small optical terminals emerging (40-60 cm telescope sufficient for LEO)

**Advantages:** No spectrum licensing (optical is unregulated); extremely high bandwidth; secure (narrow beam); small spacecraft aperture
**Limitations:** Weather-dependent (cloud cover blocks signal); requires multiple diverse OGS sites; technology still maturing; higher cost than RF for now
**Relevance:** LOW for Phase 1-2. Worth monitoring for Phase 3+ satellite deployment as the technology matures and costs decrease.

### 4.4 Backhaul Decision Matrix

| Criterion | Third-Party Modem on Relay | GSaaS | Build Own Single GS | Build Own GS Network |
|-----------|---------------------------|-------|--------------------|--------------------|
| **Time to operational** | Weeks | 1-3 months | 6-18 months | 12-24 months |
| **Upfront cost** | $300-2,000 (modem) | $0 (infrastructure) | $2,000-50,000 | $100,000-800,000 |
| **Recurring cost** | $15-150/mo + per-msg | $ per pass/minute | $5,000-20,000/yr | $30,000-200,000/yr |
| **Data sovereignty** | None (third-party network) | Partial (your data, their infra) | Full | Full |
| **Global coverage** | Iridium: 100% global | Provider-dependent | Single site: 3-8 passes/day | Multi-site: 15-30 passes/day |
| **Data rate** | Low (340B-100KB/msg) | Up to Gbps (X/Ka-band) | Up to Mbps (UHF/S-band) | Up to Gbps |
| **Latency** | ~3 min (Iridium) | 1-4 hours (next pass) | 1-6 hours (next pass) | 30 min-2 hours |
| **Regulatory burden** | None (handled by provider) | Low (provider handles) | High (licenses, site clearance) | Very high |
| **Scalability** | Cost scales with data volume | Cost scales with passes | Fixed cost; marginal per-pass cost near zero | Fixed cost; very low marginal cost |
| **Develops sovereign capability** | No | No | Yes | Yes |
| **Best for phase** | Phase 1 (HAB demo) | Phase 2-3 (early satellite ops) | Phase 2-3 (satellite ops) | Phase 3+ (operational constellation) |

### 4.5 Recommended Backhaul Strategy

The optimal strategy is a **hybrid approach that evolves with each phase:**

**Phase 1 (HAB Demonstrator):** Use an Iridium SBD or Certus 100 modem on the HAB for backhaul. This is by far the simplest path — no ground infrastructure needed, proven on HAB flights (Iowa State, 2024), and allows the team to focus engineering effort on the hub-to-relay link and payload development. Cost: ~$500-1,500 for modem + airtime.

**Phase 2 (SDR Development & HAB Testing):** Continue with Iridium backhaul on HAB for operational simplicity, but begin designing the satellite downlink path. Procure a small UHF/S-band ground station kit (e.g., Alén Space GS-Kit or GAUSS) for laboratory testing and initial satellite compatibility verification. Cost: ~$15,000-30,000.

**Phase 3 (Satellite Deployment):** 
- **Primary backhaul:** Use GSaaS (AWS Ground Station or KSATLITE) for the first 1-2 years of satellite operations. This provides professional, globally distributed downlink without the capital cost and time of building a network. Cost: ~$5,000-20,000/year depending on pass frequency.
- **Parallel investment:** Build your own ground station during satellite AIT (assembly, integration, test). By the time the satellite is operational, you have a sovereign ground station ready for testing and eventual transition.
- **Long-term target:** Transition to a 2-3 station sovereign network (e.g., one polar + two mid-latitude) for operational sovereignty. Keep GSaaS as backup/overflow capacity.

---

## 5. HAB as Demonstrator - Specific Considerations

HABs operate at 20-35 km altitude, providing line-of-sight to a large footprint. They are an excellent satellite analog:

| Factor | HAB | LEO Satellite | Similar? |
|--------|-----|---------------|----------|
| RF path | Line-of-sight from 30 km | Line-of-sight from 500-800 km | Similar physics; different link budget |
| Thermal | -40C to -60C | -40C to +80C (cycling) | Similar cold; different cycling |
| Power | Solar + battery | Solar + battery | Similar architecture |
| Payload mass | 1-5 kg | 0.5-5 kg (CubeSat) | Comparable |
| Duration | Hours to months | Years | Different |
| Recovery | Possible | Not possible | HAB advantage for iteration |
| Cost per flight | USD 1,000-3,000 | USD 500K-2M | HAB is vastly cheaper |

**HAB Payload Options:**
- **LoRa gateway on HAB + Iridium backhaul:** Low complexity, USD 1,500-3,000
- **SDR receiver on HAB + Iridium backhaul:** Medium, USD 3,000-8,000
- **Full SDR transponder on HAB:** High, USD 5,000-15,000 - directly transferable to CubeSat

**Known HAB-IoT Projects:**
- Iowa State Univ. (2024): LoRaWAN telemetry from HAB; 835 km range at 31 km altitude with SF12
- Dave Akerman (UK): Extensive LoRa HAB tracking with Raspberry Pi
- EchoStar Mobile: Benchmarked satellite IoT (LoRa-based) for HAB tracking
- SondeHub / Jay Gould: LoRa HAB tracking gateway network

---

## 6. Emerging Satellite IoT Constellations (2025-2026)

| Operator | Orbit | Technology | Status |
|----------|-------|-----------|--------|
| Lacuna Space | LEO | LoRaWAN LR-FHSS, SDR payload | Commercial; expanding |
| EchoStar Mobile | GEO | LoRaWAN S-Band | Commercial in Europe |
| Plan-S | LEO | LoRaWAN Connecta IoT | Commercial; expanding |
| Sateliot | LEO | 3GPP NB-IoT NTN | Launching |
| OQ Technologies | LEO | 3GPP NB-IoT NTN | Launching |
| Iridium NTN Direct | LEO | 3GPP NB-IoT | 2026 launch |
| Skylo | GEO | NB-IoT NTN | Commercial |
| Starlink D2C | LEO | LTE Cat-4/1/1bis | Early rollout |
| FOSSA Systems | LEO | IoT small sats | Deploying |

---

## 7. Recommended Phased Approach

### Phase 1: Immediate Prototyping (HAB + COTS) - 6 months
- **Hub:** LoRa concentrator (SX1302) + Iridium 9603N modem + Raspberry Pi for data aggregation
- **Hub-to-Relay:** LoRa (SF12, LR-FHSS for range) from hub to HAB
- **HAB Relay:** LoRa gateway (lightweight SX1302-based) + Iridium SBD/Certus 100 modem for backhaul + GPS + solar/battery
- **Backhaul:** Iridium SBD on HAB → Iridium ground network → internet
- Purpose: End-to-end data flow validation with all COTS components
- Cost: ~USD 4,000-8,000

### Phase 2: Custom SDR Development & Ground Station Setup - 8 months
- **Hub-to-Relay:** Develop custom SDR waveform (LoRa LR-FHSS or custom FSK/GMSK); test on bench, then HAB flights
- **Networking:** Implement DTN Bundle Protocol at hub, relay, and ground
- **Backhaul (HAB):** Continue Iridium for HAB; begin ground station procurement
- **Ground Segment:** Procure UHF/S-band ground station kit (Alén Space GS-Kit or GAUSS) for lab testing and initial satellite compatibility
- Same SDR hardware for HAB and future CubeSat
- Cost: ~USD 25,000-55,000

### Phase 3: Satellite Deployment - 18-24 months
- **Satellite Bus:** CubeSat bus procurement (NanoAvionics, GomSpace, EnduroSat)
- **Payload:** Integrate flight-proven SDR payload from Phase 2
- **Backhaul (Primary):** GSaaS (AWS Ground Station or KSATLITE) for first 1-2 years of satellite operations
- **Backhaul (Secondary):** Own ground station built during Phase 2, transitioned to primary over time
- **Backhaul (Emergency):** Iridium 9600-series transceiver on satellite for TT&C and low-data-rate backup
- Launch via rideshare (SpaceX Transporter, Rocket Lab, ISRO)
- Cost: ~USD 500,000-2,000,000

```mermaid
gantt
    title Phased Development Roadmap
    dateFormat  YYYY-MM
    axisFormat  %Y-%m
    section Phase 1: HAB Demo with COTS
    Hub + Iridium modem integration      :2026-07, 3M
    HAB payload with LoRa gateway        :2026-08, 4M
    End-to-end field test                :2026-11, 2M
    section Phase 2: SDR Development
    SDR waveform design and bench test   :2026-10, 5M
    SDR HAB payload integration          :2027-02, 4M
    HAB flight test with custom SDR      :2027-05, 3M
    section Phase 3: Satellite Path
    CubeSat payload design (SDR-based)   :2027-04, 6M
    CubeSat bus procurement and AIT      :2027-09, 6M
    Launch and commissioning             :2028-03, 6M
    Operational testing                  :2028-08, 4M
```

---

## 8. Key Findings

### Hub-to-Relay Link
1. **LoRaWAN-to-Satellite is commercially real today.** Lacuna Space, EchoStar Mobile, and Plan-S offer working services using LR-FHSS. The LoRa Alliance has standardized this pathway.

2. **Iridium SBD is the safest COTS option for immediate prototyping.** 100% global coverage, 3-min average latency, mature ecosystem. Cost ~USD 15/month + USD 0.15/message.

3. **Custom SDR is the bridge between HAB and satellite.** The same SDR hardware and waveforms validated on HAB flights can be space-qualified for CubeSat, providing a direct and proven development path to a sovereign hub-to-relay link.

### Relay-to-Internet Backhaul
4. **Third-party backhaul is the pragmatic starting point.** Iridium modems on the relay (TRL 9 for satellites, proven on HABs) provide immediate global backhaul with zero ground infrastructure. This is the right choice for Phase 1-2.

5. **GSaaS makes professional ground station access affordable.** Services like AWS Ground Station, KSATLITE, and Leaf Space provide globally distributed, cloud-integrated downlink at per-pass pricing — eliminating the need for upfront ground station capital. Ideal for early satellite operations.

6. **Building sovereign ground stations is viable but requires commitment.** A single UHF/S-band ground station can be built for $15,000-50,000 (COTS kit) or $2,000-5,000 (DIY). However, regulatory licensing, site selection, maintenance, and staffing add significant overhead. The break-even point vs. GSaaS is typically 3-5 years.

7. **The optimal long-term architecture is hybrid.** Use GSaaS for primary operations and surge capacity; build 1-2 sovereign ground stations for core operations and data sovereignty. This balances cost, control, and reliability.

### Cross-Cutting
8. **Store-and-Forward DTN is the correct networking architecture.** Purpose-built for intermittent connectivity at every hop. Should be implemented as the overlay network regardless of physical link choices.

9. **HAB is an ideal satellite demonstrator for the full system.** Similar RF environment, thermal, power constraints. Hardware is recoverable and iterable. A HAB can test the hub-to-relay link, the relay payload, AND the backhaul path simultaneously — at ~1/500th the cost of a satellite launch.

---

## 9. Risk Register (Top 8)

| Risk | Severity | Mitigation |
|------|----------|------------|
| Satellite constellation coverage gaps (hub-to-relay) | Medium | DTN store-and-forward buffers data until pass |
| Spectrum licensing for satellite TX (hub-to-relay) | High | Early engagement with national regulator & ITU; use ISM bands for HAB demo |
| HAB flight duration too short | Low | Multiple flights; super-pressure balloons for extended duration |
| Hub power budget insufficient for sat modem | Medium | Aggressive duty cycling; wake on predicted satellite pass (TLE-based) |
| SDR development complexity (hub-to-relay) | Medium | Start with COTS SDR + open-source GNU Radio stack; iterate on HAB |
| GSaaS costs exceeding budget for long-duration mission | Medium | Build sovereign ground station in parallel; transition when break-even reached (~3-5 years) |
| Single ground station provides insufficient pass frequency | Medium | Start with GSaaS for multi-site coverage; add sovereign stations incrementally |
| Regulatory delays for ground station licensing | High | Begin licensing process 12-18 months before needed; use GSaaS in interim |

---

## 10. References

### Industry & Commercial (Backhaul & Ground Stations)
35. NASA. "State-of-the-Art of Small Spacecraft Technology: 11.0 Ground Data Systems and Mission Operations." May 2026. https://www.nasa.gov/smallsat-institute/sst-soa/ground-data-systems-and-mission-operations/
36. AWS. "AWS Ground Station as a Service." https://aws.amazon.com/ground-station/
37. Leaf Space / satsearch. "Satellite Ground Stations: Installing Your Own vs Using an Existing Network." June 2020. https://leaf.space/satsearch_gsn_article/
38. Astralintu. "Ground Station as a Service (GSaaS): The Key to Affordable, Scalable Satellite Operations." Feb 2025. https://astralintu.com/gsaas-the-key-to-affordable-scalable-satellite-operations/
39. RBC Signals. "RBC Signals Expands Global Ground Station Network." https://rbcsignals.com/
40. ATLAS Space Operations. "Freedom Software Platform." https://atlasspace.com/
41. Infostellar. "StellarStation Ground Network." https://www.infostellar.net/
42. Swedish Space Corporation. "SSC Infinity Ground Network." https://sscspace.com/
43. Viasat. "Real-Time Earth (RTE) Ground Segment Service." https://www.viasat.com/
44. Cailabs. "TILBA-OGS Optical Ground Stations." https://www.cailabs.com/
45. WORK Microwave. "Digital Optical Ground Station Suite." https://work-microwave.com/digital-optical-groundstation/
46. Remos Space Systems. "Expedite Turnkey Ground Station." https://www.remosspace.com/
47. Libre Space. "SatNOGS — Open-Source Ground Station Network." https://satnogs.org/
48. Alén Space. "GS-Kit for UHF, VHF and S-band." https://satsearch.co/products/alenspace-gs-kit-for-uhf-vhf-and-sband-rx
49. GAUSS Srl. "Complete Ground Station Solutions." https://www.gaussteam.com/services/ground-station/
50. GomSpace. "NanoGround and HOOP Ground Solutions." https://gomspace.com/

### Industry & Commercial (Hub-to-Relay)
1. Ground Control. "LoRaWAN Data Backhaul Using Satellite Connectivity." Mar 2023. https://www.groundcontrol.com/blog/lorawan-data-backhaul-using-satellite-connectivity/
2. Ground Control. "What is the Best Satellite Network for Your IoT Application?" Oct 2024. https://www.groundcontrol.com/blog/best-satellite-network-for-iot/
3. nootropic design. "Swarm vs. Iridium For Satellite IoT." Jul 2022. https://nootropicdesign.com/projectlab/2022/07/30/swarm-vs-iridium-for-satellite-iot/
4. Hackaday. "Swarm Vs. Iridium: Which Satellite IoT Service Is Right For You?" Aug 2022. https://hackaday.com/2022/08/12/swarm-vs-iridium-which-satellite-iot-service-is-right-for-you/
5. IoT For All / LoRa Alliance. "Leveraging Satellites for Global Connectivity: The Future of NTN LoRaWAN IoT." Mar 2025. https://www.iotforall.com/ntn-lorawan-iot-satellites
6. EchoStar Mobile. "Benchmarking Satellite IoT Communications for HAB Tracking." https://echostarmobile.com/blog/benchmarking-satellite-iot-communications-for-high-altitude-balloon-tracking-part-1/
7. 3GPP. "Non-Terrestrial Networks (NTN) Overview." https://www.3gpp.org/technologies/ntn-overview
8. Iridium. "Iridium NTN Direct." https://www.iridium.com/services/iridium-ntn-direct
9. Hubble. "What Hardware Are Companies Actually Using for Satellite IoT in Production?" https://hubble.com/community/comparisons/what-hardware-are-companies-actually-using-for-satellite-iot-in-production/
10. MultiTech. "Truly Remote Monitoring Using LoRaWAN and Satellite." http://multitech.com/truly-remote-monitoring-using-lorawan-and-satellite/

### Academic Papers
11. Ledesma O, Lamo P, Fraire JA. "Trends in LPWAN technologies for LEO satellite constellations in the NewSpace context." Electronics, 2024. 39 citations. https://www.mdpi.com/2079-9292/13/3/579
12. Giambene G, Addo EO, Chen Q. "Design and analysis of low-power IoT in remote areas with NTN opportunistic connectivity." IEEE Trans., 2024. 14 citations. https://ieeexplore.ieee.org/abstract/document/10702435/
13. Gadre A, Machester Z, Kumar S. "Adapting LoRa ground stations for low-latency imaging and inference from LoRa-enabled CubeSats." ACM TOSN, 2024. 12 citations. https://dl.acm.org/doi/abs/10.1145/3675170
14. Chan CC, Al Homssi B, Al-Hourani A. "Performance Evaluation of Random Access Methods for IoT-over-Satellite." Remote Sensing, 2022. DOI: 10.3390/rs14174232
15. Chan CC, Al-Hourani A, et al. "Performance Modeling Framework for IoT-over-Satellite Using Shared Radio Spectrum." Remote Sensing, 2020. DOI: 10.3390/rs12101666
16. Birkeland R, Palma D. "An assessment of IoT via satellite." IAC, 2019. https://www.researchgate.net/publication/337464987
17. Chai W, Liu J, et al. "Satellite IoT in Practice: A First Measurement Study." ACM, 2025. https://dl.acm.org/doi/abs/10.1145/3730567.3764496
18. Stiri S, Palattella MR, et al. "Integration of terrestrial and non-terrestrial networks for extending connectivity." Elsevier, 2026. https://www.sciencedirect.com/science/article/pii/B9780443265266000025
19. "FloatingBlue: A DTN-Enabled IoT Architecture for Remote Areas." MDPI Sensors, 2024. https://www.mdpi.com/1424-8220/24/19/6218
20. Hashim IM, Al-Hourani A. "Satellite-Based Localization of IoT Devices Using Joint Doppler and Angle-of-Arrival Estimation." Remote Sensing, 2023. DOI: 10.3390/rs15235603

### Standards
21. IETF RFC 4838 - "Delay-Tolerant Networking Architecture." https://datatracker.ietf.org/doc/html/rfc4838
22. LoRa Alliance - LR-FHSS Specification for satellite IoT
23. 3GPP Release 17/18/19 - NTN Specifications

### HAB & Community
24. Akerman D. "LoRa LoRa Packets" - HAB with LoRa. http://www.daveakerman.com/?p=1850
25. Gould J. "Tracking HABs with LoRa using Raspberry Pi." May 2023. https://jaygould.co.uk/2023-05-20-hab-lora-balloon-tracking-sondehub/
26. "Testing Next-Gen Telemetry Using LoRaWAN On HAB." Iowa State Univ., 2024. DOI: 10.31274/ahac.18022
27. d3tn.com. "Integrating LoRa with DTN." Dec 2024. https://d3tn.com/blog/posts/2024-12-19-lora-dtn/
28. NASA. "Delay- and Disruption-Tolerant Networks - A Tutorial." https://www.nasa.gov/wp-content/uploads/2023/09/dtn-tutorial-v3.2-0.pdf

### SDR & Satellite Hardware
29. YTTEK. "SDRspace - LEO Satellite Communication Payload." https://yttek.com/solutions/sdrspace/
30. Alen Space. "GS-Kit for UHF, VHF and S-band." https://satsearch.co/products/alenspace-gs-kit-for-uhf-vhf-and-sband-rx
31. ISISPACE. "Full Ground Station Kit for VHF/UHF/S-band." https://www.cubesatshop.com/product/full-ground-station-kit-vhfuhfs-band/
32. FOSSA Systems. "Satellite Ground Station." https://fossa.systems/ground-stations/
33. satsearch. "SDRs for space and satellite applications." Jun 2022. https://blog.satsearch.co/2022-06-27-software-defined-radios-sdrs-for-space-and-satellite-applications
34. Frontiers. "Direct-to-satellite internet of things (DtS-IoT): a tutorial." 2026. https://www.frontiersin.org/journals/communications-and-networks/articles/10.3389/frcmn.2026.1750955/full

---

*End of Technical Feasibility Review. Compiled from web research and academic paper searches conducted 2026-06-22. All references accessed on or before this date.*
