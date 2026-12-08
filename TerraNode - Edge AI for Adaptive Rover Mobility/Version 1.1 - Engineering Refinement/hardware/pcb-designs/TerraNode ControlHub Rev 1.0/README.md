# TerraNode ControlHub — Rev 1.0

![Revision](https://img.shields.io/badge/Revision-1.0-blue)
![KiCad](https://img.shields.io/badge/KiCad-10.0-blue)
![PCB](https://img.shields.io/badge/PCB-2_Layers-green)
![Status](https://img.shields.io/badge/Status-Prototype_Design-orange)

## 1. Overview

TerraNode ControlHub Rev 1.0 is a custom-designed embedded control board developed for the TerraNode adaptive terrain mobility rover.

The board integrates motor control, power management, sensor interfacing, current monitoring and onboard data logging into a centralized PCB architecture, reducing external wiring and improving hardware organization, maintainability and reproducibility.

This revision is developed as part of **TerraNode Version 1.1 — Engineering Refinement**, marking the transition from module-based prototyping toward integrated custom hardware.

## 2. PCB Design

### Isometric View

![PCB Isometric View](images/PCB_isometric.png)

### Front and Back Views

| Front View | Back View |
|---|---|
| ![PCB Front](images/PCB_front.png) | ![PCB Back](images/PCB_back.png) |

### PCB Layout

![PCB Layout](images/PCB_layout.png)

## 3. Design Objectives

- Centralize the rover's electronic control architecture.
- Reduce external wiring and module interconnections.
- Integrate motor control and regulated power distribution.
- Enable motor current monitoring for terrain classification.
- Support onboard experimental data logging.
- Improve hardware reliability and maintainability.
- Establish a reproducible hardware platform for future revisions.
- Maintain affordable fabrication and manual assembly.

## 4. Hardware Architecture

| Subsystem | Component | Function |
|---|---|---|
| Main controller | ESP32 30-pin | Embedded processing and peripheral control |
| Motor driver | L298N | Dual-channel DC motor control |
| Voltage regulator | LM2596S-5.0 | Regulated 5 V power supply |
| Current monitoring | INA219 | Motor current and voltage measurement |
| Obstacle detection | HC-SR04 | Ultrasonic distance measurement |
| Data storage | microSD socket | SPI-based experimental data logging |
| Flyback protection | 1N5822 | Inductive transient suppression |
| Power input | 2S Li-ion battery | Main system power supply |
| Power control | External SPST switch | Manual power switching |

## 5. Technical Specifications

| Parameter | Specification |
|---|---|
| Board revision | Rev 1.0 |
| Parent project version | Version 1.1 — Engineering Refinement |
| Design software | KiCad 10.0 |
| PCB dimensions | Approximately 109 × 105.2 mm |
| Copper layers | 2 |
| Board thickness | 1.6 mm |
| PCB material | FR4 — intended fabrication specification |
| Copper thickness | 1 oz — intended fabrication specification |
| Maximum battery input | 8.4 V |
| Regulated supply | 5 V |
| Logic voltage | 3.3 V |
| Motor control channels | 2 |
| Intended motor configuration | Four DC geared motors |
| Communication interfaces | I²C, SPI, GPIO, PWM |
| Test points | 5 |
| Assembly method | Manual soldering |
| Component technology | Mixed THT and SMD |

## 6. Power Architecture

The board is designed around a 2S Li-ion battery supply.

```text
2S Li-ion Battery
        |
   Power Switch
        |
        +-------------------------------+
        |                               |
      INA219                     LM2596 Buck Converter
        |                               |
      L298N                       Regulated 5V
        |                               |
   DC Gear Motors                     ESP32
                                        |
                                  3.3V Peripherals
                                        |
                                +-------+-------+
                                |       |       |
                              INA219  microSD  HC-SR04
```

The INA219 monitors the motor power branch, supporting current-based terrain analysis and mobility experiments.

The regulated power supply provides power to the controller and associated peripherals.

## 7. Key Design Features

### Embedded Control

- ESP32-based centralized control.
- PWM-based motor speed control.
- Independent motor direction control.
- Motor enable pull-down resistors.

### Power Management

- Integrated LM2596 buck converter.
- Input and output filtering capacitors.
- Schottky catch diode.
- Dual-layer ground planes.
- External power switch interface.

### Sensor and Data Interfaces

- INA219 current monitoring interface.
- HC-SR04 ultrasonic sensor interface.
- Dedicated microSD socket.
- SPI and I²C communication.

### PCB Engineering

- Motor flyback protection diodes.
- Dedicated motor output terminals.
- Decoupling capacitors.
- ESP32 antenna keepout region.
- Accessible diagnostic test points.
- Custom component libraries.
- Manufacturing and assembly documentation.

## 8. Repository Structure

```text
TerraNode ControlHub Rev 1.0/
│
├── docs/
│   ├── DRC_Report.rpt
│   ├── ERC_Report.rpt
│   └── Schematic.pdf
│
├── images/
│   ├── PCB_back.png
│   ├── PCB_front.png
│   ├── PCB_isometric.png
│   └── PCB_layout.png
│
├── libs/
│
├── manufacturing/
│   ├── assembly/
│   ├── cpl/
│   ├── gerbers/
│   ├── TerraNode ControlHub Rev 1.0_BOM.csv
│   ├── TerraNode ControlHub Rev 1.0_BOM - Purchase.csv
│   └── TerraNode ControlHub Rev 1.0 gerbers.zip
│
├── TerraNode ControlHub Rev 1.0.kicad_pcb
├── TerraNode ControlHub Rev 1.0.kicad_sch
├── TerraNode ControlHub Rev 1.0.kicad_pro
├── fp-lib-table
├── sym-lib-table
└── README.md
```

## 9. Engineering Documentation

| Document | Description |
|---|---|
| [Schematic](docs/Schematic.pdf) | Complete electrical schematic |
| [ERC Report](docs/ERC_Report.rpt) | Electrical rule check results |
| [DRC Report](docs/DRC_Report.rpt) | PCB design rule check results |
| [Complete BOM](manufacturing/) | Component specifications and sourcing information |
| [Purchase BOM](manufacturing/) | Components required for procurement |
| [Gerber Files](manufacturing/gerbers/) | PCB fabrication files |
| [CPL Files](manufacturing/cpl/) | Component placement coordinates |
| [Assembly Drawing](manufacturing/assembly/) | Component placement reference |
| [Manufacturing Package](manufacturing/) | PCB fabrication archive |

## 10. Manufacturing

The PCB manufacturing package includes:

- Front and back copper layers.
- Front and back solder mask layers.
- Front and back silkscreen layers.
- Front and back solder paste layers.
- Board outline.
- Plated through-hole drill file.
- Non-plated through-hole drill file.
- Gerber job file.
- Bill of materials.
- Component placement file.
- Assembly drawing.

Rev 1.0 is intended for low-cost bare PCB fabrication followed by manual component assembly and hardware validation.

## 11. Development Status

| Milestone | Status |
|---|---|
| Hardware architecture | Completed |
| Component selection | Completed |
| Schematic design | Completed |
| Footprint assignment | Completed |
| PCB placement | Completed |
| PCB routing | Completed |
| Copper zone implementation | Completed |
| ERC and DRC report generation | Completed |
| 3D visualization | Completed |
| Manufacturing file generation | Completed |
| BOM preparation | Completed |
| Assembly documentation | Completed |
| Final electrical verification | Pending |
| PCB fabrication | Pending |
| Component assembly | Pending |
| Hardware bring-up | Pending |
| Rover integration | Pending |
| Experimental validation | Pending |

## 12. Hardware Validation Plan

Following fabrication and assembly, the board will undergo:

- Visual inspection and continuity testing.
- Power rail short-circuit testing.
- Current-limited initial power-up.
- LM2596 output voltage and ripple measurement.
- ESP32 boot and communication testing.
- Individual motor channel testing.
- Motor current and thermal characterization.
- INA219 measurement validation.
- HC-SR04 functional testing.
- microSD read/write testing.
- Integrated rover operation.
- Extended operational reliability testing.

## 13. Known Limitations

- L298N motor driver efficiency and thermal limitations.
- Motor stall current and overload protection require validation.
- LM2596 regulation may be affected by battery discharge and voltage sag.
- INA219 measurement range depends on the installed shunt resistor.
- High-current PCB routing requires thermal verification.
- HC-SR04 operation at 3.3 V is module-dependent.
- Physical hardware performance has not yet been experimentally validated.

## 14. Future Revision Improvements

- Higher-efficiency MOSFET-based motor driver.
- Improved motor overload protection.
- Optimized power distribution and high-current routing.
- Dedicated encoder interfaces.
- Dedicated IMU and additional sensor interfaces.
- Improved voltage regulation efficiency.
- Reverse-polarity and battery protection.
- Reduced PCB dimensions.
- Improved electromagnetic compatibility.
- Further hardware integration and modular expansion.

---

**Hardware:** TerraNode ControlHub Rev 1.0  
**Project Phase:** Version 1.1 — Engineering Refinement  
**Design Type:** Custom Embedded Robotics Controller  
**Development Status:** Pre-fabrication Prototype
