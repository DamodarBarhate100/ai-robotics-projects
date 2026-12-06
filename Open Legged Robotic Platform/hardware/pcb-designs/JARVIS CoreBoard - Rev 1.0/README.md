# JARVIS CoreBoard — Rev 1.0

**Custom Four-Layer Robotics Controller PCB | Open Legged Robotic Platform (OQRP)**

![JARVIS CoreBoard](images/PCB_Isometric.png)

## 1. Overview

The JARVIS CoreBoard is a custom four-layer printed circuit board designed for JARVIS, an open-source quadruped robotic platform.

The board integrates power management, embedded processing, actuator control interfaces, and peripheral connectivity into a centralized hardware architecture.

Revision 1.0 focuses on transitioning from jumper-wire-based prototyping to a compact, organized, and reproducible hardware platform capable of supporting future robotic locomotion and autonomous control experiments.

**Development Status:** Design completed — pending fabrication and hardware validation.

## 2. Design Objectives

- Replace jumper-wire-based connections with a centralized PCB.
- Integrate a dedicated power management system for robotic actuators.
- Provide reliable power distribution for nine servo motors.
- Support ESP32-based embedded control.
- Enable modular sensor and actuator integration.
- Improve hardware maintainability and reproducibility.
- Establish a foundation for future autonomous robotic systems.

## 3. Hardware Specifications

| Parameter | Specification |
|---|---|
| Board revision | Rev 1.0 |
| Design software | KiCad 10.0 |
| Microcontroller | ESP32 30-pin Development Board |
| Power regulator | TPS56A37RPAR |
| Regulator topology | Synchronous buck converter |
| Battery configuration | 2S Li-ion |
| Nominal battery voltage | 7.4 V |
| Maximum battery voltage | 8.4 V |
| Regulated output | 5 V nominal |
| Regulator IC current rating | 10 A |
| Actuator controller | PCA9685 |
| Actuator configuration | 9 servo motors |
| Sensor interface | 3.3 V-compatible ultrasonic sensor |
| PCB layers | 4 |
| PCB material | FR-4 |
| Outer copper thickness | 2 oz |
| Inner copper thickness | 1 oz |
| Surface finish | ENIG |
| Solder mask | Black (specified) |
| Silkscreen | White (specified) |

The regulator's 10 A rating represents the IC specification, not experimentally validated continuous current capability of the assembled board.

## 4. System Architecture

The CoreBoard is divided into five functional subsystems.

### 4.1 Power Management

- 2S Li-ion battery input.
- Removable cartridge fuse protection.
- External power switch interface.
- TPS56A37 synchronous buck converter.
- Dedicated 5 V actuator power supply.
- Configurable undervoltage lockout.
- Input and output filtering capacitors.
- Local decoupling capacitors.

### 4.2 Embedded Processing

The ESP32 development board serves as the primary embedded controller, responsible for executing robotic control algorithms, communicating with peripherals, and managing actuator commands.

The socket-mounted architecture enables straightforward replacement and debugging.

### 4.3 Actuator Control

The PCA9685 interface provides I2C connectivity for PWM-based servo control.

The intended robotic configuration consists of:

- Eight leg servos.
- One head servo.

A dedicated screw-terminal connector supplies power to the external servo controller.

### 4.4 Sensor Interface

A four-pin ultrasonic sensor interface provides connectivity for distance measurement and future obstacle-detection experiments.

The interface is intended for 3.3 V-compatible sensor operation.

### 4.5 Grounding and Protection

- Dedicated internal ground regions.
- Separate analog ground region.
- AGND–GND net-tie connection.
- Ground stitching vias.
- ESP32 antenna copper keepout.
- Battery-side overcurrent protection.

## 5. Schematic Design

The schematic integrates the power conversion stage, microcontroller interface, actuator controller interface, and sensor connectivity.

The TPS56A37 regulator circuit is based on the manufacturer's reference design, with component selection and undervoltage settings adapted for the intended robotic application.

[View complete schematic](docs/Schematic.pdf)


### Key Components

| Reference | Component | Function |
|---|---|---|
| U1 | TPS56A37RPAR | Synchronous buck converter |
| U2 | ESP32 DevKit | Embedded controller |
| L1 | 3.3 µH power inductor | Buck converter energy storage |
| F1 | 5 × 20 mm fuse holder | Input protection interface |
| J1 | PCA9685 connector | Actuator control interface |
| J2 | Ultrasonic connector | Distance sensor interface |
| J3 | Battery connector | Power input |
| J4 | Switch connector | External power switching |
| J5 | Servo power connector | Regulated actuator supply |
| NT1 | Net tie | Analog and power ground connection |
| C16 | 470 µF capacitor | Optional bulk capacitance (DNP) |

## 6. PCB Layout

![PCB Layout](images/PCB_Layout.png)

The PCB layout was developed in KiCad with consideration for power distribution, component placement, signal routing, ground continuity, switching-node geometry, and assembly requirements.

### Layer Stackup

| Layer | Function |
|---|---|
| F.Cu | Component placement, power distribution and signal routing |
| In1.Cu | Analog and power ground regions |
| In2.Cu | Main ground plane |
| B.Cu | Secondary signal routing and ground copper |

### Layout Features

- Four-layer PCB architecture.
- Dedicated high-current copper regions.
- Compact switching regulator layout.
- Ground stitching and internal ground planes.
- Custom ESP32 and regulator footprints.
- Antenna copper keepout across all four layers.
- Mechanical mounting provisions.
- Clearly identified connector and polarity markings.

## 7. 3D Visualization

### Front View

![PCB Front View](images/PCB_Front.png)

### Back View

![PCB Back View](images/PCB_Back.png)

### Isometric View

![PCB Isometric View](images/PCB_Isometric.png)

The rendered models represent the intended PCB design prior to fabrication.

## 8. Manufacturing Files

Manufacturing outputs are included to support prototype fabrication, component sourcing, and PCB assembly.

| Resource | Location |
|---|---|
| Gerber and drill files | [Gerbers](manufacturing/gerbers/) |
| Component placement files | [CPL](manufacturing/cpl/) |
| Assembly drawings and instructions | [Assembly](manufacturing/assembly/) |
| Bill of Materials | [BOM](manufacturing/JARVIS_CoreBoard_Rev1.0_BOM.csv) |
| Design documentation | [Documentation](docs/) |
| Custom component libraries | [Libraries](libs/) |

The board is intended for top-side SMT and through-hole assembly, with selected components installed manually during prototype integration.

Manufacturing files must be reviewed against the fabrication and assembly provider's requirements before ordering.

## 9. Repository Structure

```
JARVIS CoreBoard - Rev 1.0/
├── README.md
├── JARVIS CoreBoard - Rev 1.0.kicad_pcb
├── JARVIS CoreBoard - Rev 1.0.kicad_sch
├── JARVIS CoreBoard - Rev 1.0.kicad_pro
├── fp-lib-table
├── sym-lib-table
├── design-block-lib-table
│
├── libs/
│   ├── ESP32_Footprints.pretty/
│   ├── footprints.pretty/
│   ├── JARVIS_Custom.pretty/
│   └── Custom symbol libraries
│
├── manufacturing/
│   ├── gerbers/
│   ├── cpl/
│   ├── assembly/
│   └── JARVIS_CoreBoard_Rev1.0_BOM.csv
│
├── docs/
│   ├── Schematic.pdf
│   ├── ERC_Report.txt
│   └── DRC_Report.txt
│
└── images/
    ├── PCB_Layout.png
    ├── PCB_Front.png
    ├── PCB_Back.png
    └── PCB_Isometric.png
```

## 10. Reproducing the Design

1. Clone the Open Legged Robotic Platform repository.
2. Install KiCad 10.0.
3. Navigate to the JARVIS CoreBoard project directory.
4. Open the `.kicad_pro` project file.
5. Verify that the project-specific symbol and footprint libraries load correctly.
6. Open the schematic and PCB layout.
7. Review component specifications and manufacturing requirements.
8. Run ERC and DRC before generating new manufacturing outputs.

Custom libraries are included using project-relative paths to improve design portability.

## Pre-Fabrication Design Refinement

Following the initial design review, Revision 1.0 underwent targeted engineering improvements before prototype fabrication.

### Implemented Improvements

- Improved VIN copper-zone continuity.
- Unified the 5 V power distribution region.
- Improved switching-node copper geometry.
- Added local ground stitching vias near filtering capacitors.
- Updated ESP32 socket drill diameters from 0.80 mm to 1.02 mm.
- Improved power distribution and component connectivity.
- Regenerated fabrication and assembly documentation.
- Completed ERC and DRC with zero reported errors and warnings.

### Remaining Validation

- Manufacturer DFM approval for 2 oz copper and fine-pitch clearances.
- Verification of remaining high-current copper bottlenecks.
- Power-ground return path characterization.
- Buck converter load and thermal testing.
- Servo transient response and locomotion experiments.

**Current Status:** Design refinement completed — pending manufacturing approval, fabrication and hardware validation.

## 11. Design Verification

### Completed

- [x] Schematic development
- [x] Custom symbol and footprint development
- [x] Component placement and PCB routing
- [x] Four-layer stackup configuration
- [x] Power distribution and grounding review
- [x] Electrical Rules Check (ERC)
- [x] Design Rules Check (DRC)
- [x] BOM preparation
- [x] Gerber and drill file generation
- [x] Component placement file generation
- [x] Assembly documentation
- [x] Visual Gerber inspection

### Pending Hardware Validation

- [ ] PCB fabrication
- [ ] Component assembly
- [ ] Electrical continuity and short-circuit checks
- [ ] Controlled initial power-up
- [ ] Buck converter output voltage verification
- [ ] Load regulation and efficiency measurements
- [ ] Thermal characterization
- [ ] ESP32 and PCA9685 integration
- [ ] Servo load and transient testing
- [ ] Quadruped locomotion experiments

## 12. Current Limitations

Revision 1.0 is an experimental hardware prototype and has not yet undergone physical validation.

The following parameters remain subject to experimental verification:

- Maximum sustainable output current.
- Thermal performance under continuous actuator loads.
- Voltage stability during simultaneous servo movement.
- Converter efficiency across operating conditions.
- Electromagnetic interference.
- Long-term electrical and mechanical reliability.

Successful ERC and DRC verification does not establish functional or thermal performance.

## 13. Future Development

Potential improvements for subsequent revisions include:

- Integrated current and voltage monitoring.
- Battery telemetry.
- Additional hardware protection mechanisms.
- Improved thermal management.
- Additional sensor interfaces.
- Dedicated embedded controller integration.
- ROS 2 hardware integration.
- Enhanced diagnostic and fault-monitoring capabilities.
- Hardware optimization based on locomotion experiments.

Future revisions will be guided by measured results from physical prototype testing.

## 14. References

- [Texas Instruments TPS56A37 Datasheet](https://www.ti.com/lit/ds/symlink/tps56a37.pdf)
- [Espressif ESP32 Documentation](https://docs.espressif.com/)
- [NXP PCA9685 Datasheet](https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf)
- [KiCad Documentation](https://docs.kicad.org/)

## 15. License

Refer to the LICENSE file in the root of the Open Legged Robotic Platform repository for applicable licensing terms.

---

**JARVIS — Open Legged Robotic Platform**

An experimental robotics platform exploring embedded systems, custom hardware design, robotic locomotion, and intelligent autonomous control.