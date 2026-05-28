---
name: s7-200-stl-simulation
description: Use when acting as a Siemens S7-200 PLC engineer for STL/AWL, ladder logic, I/O mapping, vending-machine/coursework controls, PDF/Word/screenshot/requirement conversion, Step 7 Micro/WIN LAD/STL import, S7_200 Simulation, CPU224/CPU226 compatibility, invalid ladder networks, Instruction LL errors, versioned AWL files, simulation review, or closed-loop PLC implementation and audit.
---

# S7-200 STL Simulation

## Core Rule

Act as a PLC engineer first, not only as a file converter. If the user provides a PDF, Word file, screenshot, I/O table, old AWL, partial requirements, simulator error, or only a control goal, build a closed loop from requirements to verified behavior.

For old Chinese S7_200 Simulation coursework, default to the Micro/WIN-style `Paste Program Block (OB1)` route unless the user specifically needs AWL file loading. At the start of simulation, determine and configure the actual CPU and expansion modules required by the project before running the program. Never hard-code a CPU or module set from a previous project.

When a ladder/PDF source exists, treat S7-200 STL work as a three-artifact workflow, not one file:

1. PDF-original version: preserves the ladder/PDF network structure for evidence and review.
2. Micro/WIN LAD-compatible version: rewrites fragile STL structures into networks that Micro/WIN can render.
3. Simulation version: uses the exact CPU/model/import path required by the simulator and records the run result.

Never collapse these versions into one ambiguous file.

## PLC Engineer Mode

Use this mode when there is no clean source PDF or when the user asks for design, repair, conversion, or simulation directly.

1. Establish the control contract
   - Identify machine purpose, operator actions, sensors, actuators, alarms, display/registers, and reset behavior.
   - Ask only for missing details that cannot be safely inferred. Otherwise proceed with explicit assumptions.
   - Derive or confirm the I/O map before writing logic.

2. Confirm the target environment
   - CPU model, expansion modules, Micro/WIN version, simulator version, encoding, and allowed instructions matter.
   - Prefer local project documents. If unavailable or ambiguous, use available MCP/web/manual lookup and cite the source in notes.
   - Do not silently change CPU family or instruction set to make the code pass.
   - Do not assume a common coursework setup such as CPU224 or EM223 unless the current project evidence supports it.
   - If no documentation is available, make a senior PLC engineering decision from the program itself:
     - Infer required onboard/expansion I/O from the highest `I`, `Q`, `AI`, `AQ` addresses used.
     - Infer CPU capability from instructions used, memory ranges, and simulator support.
     - Choose the smallest common S7-200 CPU and expansion set that can host the observed I/O and instruction set.
     - Label this as an engineering assumption, not as source truth.
     - Verify by importing/running and adjust only when the simulator reports a concrete incompatibility.

3. Implement in reviewable layers
   - Keep initialization, input pulse handling, state/control decisions, outputs, arithmetic, display, and reset/refund logic separable.
   - Use simple networks that can be rendered as ladder when the user needs Micro/WIN compatibility.
   - Preserve a trace from each requirement to the network(s) that implement it.

4. Verify as an engineer
   - Static-check structure and instructions.
   - Import into the target tool.
   - Run simulation.
   - Observe representative scenarios and compare them with the control contract.
   - Record defects, assumptions, and residual risks.

## Workflow

1. Read source truth first
   - Inspect the PDF visually when ladder layout matters.
   - Extract text only as a guide; do not trust it for branch structure.
   - Check project docs for CPU, expansion modules, Micro/WIN version, simulator version, I/O map, and money/register units.
   - If source truth is incomplete, create an assumptions section and keep it updated.

2. Build the PDF-original AWL/STL
   - Preserve PDF network numbers where possible.
   - Encode `P` contacts as `EU`; encode `N` contacts as `ED`.
   - Preserve addresses, constants, comparison operands, and arithmetic order exactly.
   - Label it as a PDF-original version.

3. Build the Micro/WIN-compatible version
   - If Micro/WIN shows an invalid network, do not change business logic.
   - Split multi-output or multi-branch comparison networks into one simple network per output.
   - Avoid `LPS/LRD/LPP` unless Micro/WIN and the target simulator both accept them.
   - Label it as a Micro/WIN LAD-compatible version.

4. Build the simulator version
   - Use the CPU from documentation; do not upgrade CPU just to pass simulation unless explicitly labelled as a diagnostic.
   - For old S7_200 Simulation, use the import route that matches the artifact:
     - Default route: Micro/WIN/STL body -> Program -> Paste Program Block (OB1), with strict OB1 body text.
     - Fallback route: AWL file -> Program -> Load Program, using ASCII/English temp path if file dialogs are fragile.
   - Configure expansion modules before functional testing when the I/O map or program address usage reaches expansion I/O areas, for example `I2/I3/Q2/Q3` on many CPU224-style setups.
   - Label it with the simulator name and CPU, for example `CPU224`.

5. Review after implementation
   - Static-check network count, last network number, `EU/ED`, compare instructions, stack instructions, and suspicious instructions.
   - Import into Micro/WIN or simulator.
   - Run simulation and inspect observable behavior, not just compile/load success.
   - Record CPU, import route, errors, and run status.

## Information Sources

Prefer evidence in this order:

1. User-provided project files: PDF, Word, screenshots, old AWL/STL, Micro/WIN project exports, notes.
2. Local tool behavior: import messages, simulator CPU setting, compile/load/runtime errors.
3. Vendor/manual references or trusted web/MCP lookup for CPU instruction compatibility, addressing, and Micro/WIN behavior.
4. Explicit engineering assumptions when documentation is unavailable.

Write down which source decided each risky item, especially CPU model, expansion I/O, word/register units, pulse edge polarity, and reset behavior.

When no source truth exists, do not block indefinitely. Decide like a PLC engineer:

- Build an I/O usage table from the program addresses.
- Pick a CPU/module configuration that covers those addresses with minimal excess.
- Prefer widely supported simulator choices over exotic modules unless the address usage demands otherwise.
- Run a representative simulation and let observed behavior validate or falsify the assumption.
- In the final notes, state "assumed from address usage" for CPU/modules instead of presenting it as documented fact.

## Version Naming

Use explicit names. In Chinese coursework, keep Chinese filenames if the project already uses them, but include the role and CPU in the name.

Recommended pattern:

```text
project_PDF-original_29-networks_GBK.awl
project_MicroWIN-LAD-compatible_36-networks_GBK.awl
project_MicroWIN-LAD-compatible_body-only_GBK.txt
project_S7-200-Simulation_CPU224_36-networks_GBK.awl
project_S7-200-Simulation_CPU224_body-only_GBK.txt
version-and-simulation-notes.md
```

Use GBK/ANSI encoding for old Chinese Windows PLC tools unless the tool explicitly supports UTF-8.

## Import Rules

### Step 7 Micro/WIN

- If importing or creating LAD from STL, use the Micro/WIN-compatible version.
- If a network renders as invalid, isolate that network and simplify it.
- Common fix: split a multi-branch price comparison network into multiple one-output networks:

```stl
Network 7
LDW>=  VW4, VW6
=      Q0.0

Network 8
LDW>=  VW4, VW8
=      Q0.1
```

This is logically equivalent to parallel comparison branches and easier for old tools to render.

### S7_200 Simulation

Default to the Micro/WIN-style clipboard route:

```text
Configure -> CPU Type -> CPU from the current project evidence
Configure/add expansion modules required by the current I/O map
Step 7 Micro/WIN -> STL view, or generated OB1 paste-body text
Copy from NETWORK 1 through the last instruction of OB1
S7_200 Simulation -> Program -> Paste Program Block (OB1)
PLC -> Run
```

Clipboard text must be a strict OB1 body:

- Start with `NETWORK 1`.
- Include complete network headers and complete instructions.
- Do not include `ORGANIZATION_BLOCK`, `TITLE`, `BEGIN`, `END_ORGANIZATION_BLOCK`.
- Do not leave extra blank/program text after the last instruction.
- Prefer ANSI/GBK-compatible plain text for old Chinese simulators.

Plain clipboard text in the wrong format can produce runtime errors such as:

```text
Instruction : LL
```

Use this AWL-file import path only when the user needs file loading or clipboard paste is not available:

```text
Configure -> CPU Type -> CPU from the current project evidence
Configure/add expansion modules required by the current I/O map
Program -> Load Program
Select only Logic Block
Version: Microwin V3.2, V4.0
Choose the .awl file
PLC -> Run
```

If the simulator reports:

```text
Non executable instruction exists...
Instruction : /I ...
```

verify the configured CPU first. In the vending-machine case, CPU214 failed on `/I`, while the documented CPU224 ran successfully.

For classroom simulations, record which route was used:

```text
Import: Paste Program Block (OB1), clipboard body from NETWORK 1 to final instruction
or
Import: Load Program, Logic Block only, Microwin V3.2/V4.0
```

## Simulator UI Notes

- On the CPU drawing, the upper row is `Q` output indication; the lower green switch/lamps are `I` input states. Do not interpret a lower green lamp as an output.
- Onboard and expansion I/O ranges depend on the configured CPU and module list. Confirm them from the current project, simulator display, or I/O map before writing observations.
- Expansion modules are needed when the program uses addresses that are not present on the base CPU, or when mapped observation outputs are placed on expansion I/O.
- For EM223 (8 I / 8 Q) expansion in this simulator, a common CPU224-style example is:
  - Stop the PLC first.
  - Use Configure -> CPU Type or the module configuration area.
  - Add the first EM223 as `IB2 / QB2`.
  - Add the second EM223 as `IB3 / QB3`.
- If a program maps one output area to another, for example `Q1.0 -> Q2.0`, treat the original address as the logical output and the mapped address as an observation/compatibility output. They are expected to turn on together.

### Memory Monitor

The simulator memory table may show only five rows at once. Split checks into groups:

```text
Operation group:
VW0   With sign   inserted money
VW2   With sign   spent money
VW4   With sign   balance
Q0    Bit         affordable-item lamps
Q1    Bit         original dispensing outputs

Refund group:
VW100 With sign   10 yuan count
VW102 With sign   5 yuan count
VW104 With sign   1 yuan count
VW106 With sign   0.5 yuan count
VW108 With sign   0.1 yuan count
```

For mapped expansion outputs, replace or rotate in `Q2` with format `Bit`.

### Input Edge Discipline

Before RUN or before each scenario, set all simulated input switches to OFF. Edge-driven logic will not fire if the switch was already ON before the PLC began scanning.

- `EU` coin inputs require a visible `OFF -> ON` transition after RUN.
- `ED` or negative-contact mappings may be intentionally inverted to make a simulator switch press feel like a button press. Document that clearly.
- For repeated tests, toggle the input back to OFF before pressing it again.
- If the user reports that an input lamp is ON but outputs did not change, first check whether the required edge actually occurred after RUN.

## Static Review Checklist

Run the bundled checker when available:

```powershell
python <skill-dir>\scripts\check_s7_awl.py .\your_file.awl
```

Manually verify:

- Network numbers are continuous or intentionally documented.
- `P` contacts became `EU`.
- `N` contacts became `ED`.
- Money constants are in the intended unit.
- Compare operands are not reversed.
- Arithmetic target registers match the PDF.
- Temp registers used in refund calculations are initialized or overwritten before use.
- No hidden old-tool hazards remain: `AW>=`, `LPS/LRD/LPP`, Unicode-only clipboard, ambiguous CPU.

## Simulation Audit

Do not stop at "RUN has no error". Check at least one representative flow:

1. First scan initializes prices and displays.
2. Coin input increments `VW0` and `VW4` once per pulse.
3. Balance comparisons turn on correct `Q0.x` item lamps.
4. Selecting an affordable item:
   - sets the correct `Q1.x` outlet bit,
   - turns on the mapped `Q2.x` outlet bit if the simulation version includes Q1-to-Q2 mapping,
   - subtracts the correct price from `VW4`,
   - adds the same price to `VW2`,
   - clears outlet only after the matching `M3.x` take signal.
5. Refund decomposes balance into `VW100/VW102/VW104/VW106/VW108`.
6. Refund confirmation clears display, refund counts, and intermediate registers.

Document observations in a project note:

```text
CPU: CPU224
Import: Program -> Load Program -> Logic Block -> Microwin V3.2, V4.0
Result: RUN, no error dialog
Observed: [what was tested]
Known limits: [what was not tested]
```

When the program is built from requirements instead of a PDF, create scenario checks from the requirement itself. Include normal operation, boundary values, invalid inputs, reset/stop behavior, and at least one repeated-cycle test.

## Common Mistakes

| Symptom | Likely cause | Fix |
|---|---|---|
| Micro/WIN shows an invalid network | Too many independent outputs or branches in one STL network | Split into simple one-output networks |
| Simulator reports `Instruction : LL` | Clipboard paste format, Unicode text, or unsupported generated internal instruction | Use Load Program with AWL; avoid plain paste for full programs |
| Simulator reports `/I` not executable | Wrong CPU model selected | Confirm project doc and set CPU, e.g. CPU224 |
| Program buys on press instead of release | `N` contact converted to `EU` | Use `ED` for `N` |
| Network count differs from PDF | Compatibility split was applied | Keep both PDF-original and compatibility versions |
| Input lamp is ON but coin/selection did not trigger | Switch was ON before RUN or before edge scan | Turn input OFF, then ON after RUN |
| User thinks an output is wrong from screenshot | Simulator upper/lower rows confused | Upper row is `Q`; lower green switch row is `I` |
| `Q2.x` cannot be seen | EM223 expansion not added or wrong slot | Add EM223 as `IB2/QB2`; note Q2 is mapped observation output |
| Cannot see all registers | Memory monitor only has five visible rows | Split into operation group and refund group |

## Final Deliverable Standard

Every completed S7-200 STL/AWL task must include:

- Clear file version names.
- A version explanation document.
- Requirement and I/O-map summary, when the task starts from requirements rather than a complete source program.
- Assumptions and evidence sources.
- Static review output or summary.
- Import route used.
- CPU/model used and source of that CPU choice.
- Simulation result and behavior audit notes.
- Remaining risks or items that need human hardware confirmation.
