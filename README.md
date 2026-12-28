# Arduino Vault

**Embedded systems foundations for robotics · Arduino / C++**

A linked engineering notebook built during a mentor-led Arduino course. It documents circuit design, microcontroller programming, debugging and event-driven control through progressive project exercises.

**76 notes** · **12 project exercises** · **13 debugging topics**

[Start studying](00%20Home/%F0%9F%8F%A0%20Home.md) · [Concept index](00%20Home/%F0%9F%93%9A%20Concept%20Index.md) · [Capstone case study](07%20Projects/P12%20Smart%20Environment%20Monitor.md)

> [!NOTE]
> This is a learning vault, not a standalone firmware package. The notes record Tinkercad exercises, code snippets and design decisions. Full capstone firmware, reproducible simulator files and physical-hardware test evidence are not included in this repository.

## Featured case study — Smart Environment Monitor

The final exercise combines temperature and light sensing with a four-state control system. The design illustrates how the same architecture can extend to robotics sensor processing and actuator control.

```mermaid
flowchart LR
    T["TMP36 temperature"] --> F["Moving average filters"]
    L["LDR light"] --> F
    F --> S["Control FSM / hysteresis"]
    B["Button edge"] --> S
    S --> I["LED indicators"]
    S --> A["Non-blocking alarm sequencer"]
    S --> R["Serial telemetry"]
    F --> R
```

| Design element | Documented implementation |
|---|---|
| Control state | NORMAL, BORDERLINE, ALERT_ACTIVE, ALERT_ACKNOWLEDGED |
| Signal processing | Circular-buffer moving average; separate entry/exit thresholds |
| Scheduling | Non-blocking timing with `millis()`; six-step buzzer sub-FSM |
| Design review | Explicit recovery-before-acknowledgement priority, buffer types and initialization |
| Open limitation | Fixed light thresholds; adaptive baseline calibration is a proposed improvement |

The design note separates inputs, decisions and outputs. Output functions consume the current state rather than processing sensor values themselves.

[Read the capstone](07%20Projects/P12%20Smart%20Environment%20Monitor.md) · [FSM pattern](05%20Coding%20Patterns/State%20Machines.md) · [Transition priority](06%20Debugging/State%20Transition%20Priority%20Bug.md)

## Knowledge map

| Area | Notes | Topics |
|---|---:|---|
| [Fundamentals](01%20Fundamentals/) | 6 | Microcontrollers, memory, clock, Uno vs Nano |
| [Board and Circuits](02%20Board%20and%20Circuits/) | 9 | Pin functions, breadboard topology, Ohm’s law, voltage dividers |
| [Components](03%20Components/) | 9 | Sensors, actuators, resistors and buttons |
| [Signals and Communication](04%20Signals%20and%20Communication/) | 6 | PWM, UART, I²C, SPI and interrupts |
| [Coding Patterns](05%20Coding%20Patterns/) | 12 | Non-blocking scheduling, FSMs, filtering and hysteresis |
| [Debugging](06%20Debugging/) | 13 | Hardware/software failure modes and root-cause notes |
| [Projects](07%20Projects/) | 12 | Progressive exercises, from LED blink to a multi-sensor monitor |
| [Reference](08%20Reference/) | 5 | Circuit checklist, API reference, glossary and corrections |
| [Review](09%20Review/) | 2 | Learning reflection and next steps |

## Project progression

| Exercise | Engineering skill |
|---|---|
| [P01 Basic LED Blink](07%20Projects/P01%20Basic%20LED%20Blink.md) | GPIO output and timing |
| [P02 Challenge Blink](07%20Projects/P02%20Challenge%20Blink.md) | Loops and timing |
| [P03 Button Controlled LED](07%20Projects/P03%20Button%20Controlled%20LED.md) | Digital input and pull-ups |
| [P04 Toggle LED](07%20Projects/P04%20Toggle%20LED.md) | Edge detection and state |
| [P05 Potentiometer LED Brightness](07%20Projects/P05%20Potentiometer%20LED%20Brightness.md) | ADC-to-PWM mapping |
| [P06 Pot Controlled Blink Speed](07%20Projects/P06%20Pot%20Controlled%20Blink%20Speed.md) | Variable blink timing |
| [P07 Thermometer with Buzzer](07%20Projects/P07%20Thermometer%20with%20Buzzer.md) | Temperature sensing and alarm |
| [P08 Non-Blocking Blink and Button](07%20Projects/P08%20Non-Blocking%20Blink%20and%20Button.md) | Concurrent tasks without blocking |
| [P09 Traffic Light](07%20Projects/P09%20Traffic%20Light.md) | Finite-state control |
| [P10 Pedestrian Crossing](07%20Projects/P10%20Pedestrian%20Crossing.md) | Dual timers and pedestrian request |
| [P11 TMP36 Servo LED](07%20Projects/P11%20TMP36%20Servo%20LED.md) | Filtering, hysteresis and servo control |
| [P12 Smart Environment Monitor](07%20Projects/P12%20Smart%20Environment%20Monitor.md) | Multi-sensor FSM and alarm sequencing |

## Engineering practices

- [Hardware debugging](06%20Debugging/Hardware%20Debugging%20Process.md) and [software debugging](06%20Debugging/Software%20Debugging%20Process.md): isolate faults before changing the system.
- [Non-blocking timing](05%20Coding%20Patterns/millis%20Non-Blocking%20Pattern.md) and [modular architecture](05%20Coding%20Patterns/Modular%20Code%20Architecture.md): keep the control loop responsive and readable.
- [Moving average](05%20Coding%20Patterns/Moving%20Average%20Filter.md) and [hysteresis](05%20Coding%20Patterns/Hysteresis.md): smooth noisy inputs and avoid threshold chatter.
- [Circuit checklist](08%20Reference/Circuit%20Design%20Checklist.md) and [corrections log](08%20Reference/Mistakes%20and%20Corrections%20Log.md): record design decisions and lessons learned.

## How to use the vault

**On GitHub:** use the direct links above to open individual notes.

**In Obsidian:** clone this repository and open the cloned folder as a vault. Open the [Home note](00%20Home/%F0%9F%8F%A0%20Home.md) to follow the study, debugging, project or revision path. Obsidian resolves the internal wiki-links and shows their graph connections.

```bash
git clone https://github.com/Relvixx/Arduino-Vault.git
```

**Check navigation:** from the repository root, run the following Python 3.9+ command. It checks local wiki-link targets and inline Markdown paths outside fenced examples; it does not compile Arduino sketches or test hardware.

```bash
python3 scripts/check_vault.py
```

## Next steps

The [learning roadmap](09%20Review/What%20to%20Study%20Next.md) identifies practical I²C peripherals, interrupts, EEPROM persistence, motor control and introductory PID control. The [final reflection](09%20Review/Final%20Reflection.md) records the course progression and remaining skills to practice.

---

Maintained by **Rahul Chaudhari** ([Relvixx](https://github.com/Relvixx)) as part of a robotics and embedded systems learning portfolio.
