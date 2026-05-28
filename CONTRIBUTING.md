# Contributing

Thanks for helping improve this S7-200 workflow skill.

## Good Contributions

- Add real simulator failure modes and fixes.
- Improve Micro/WIN/STL import compatibility guidance.
- Add small AWL/STL fixtures that can be shared publicly.
- Improve `scripts/check_s7_awl.py` with deterministic static checks.
- Clarify CPU/module inference rules without hard-coding one project as a universal default.

## Before Opening a PR

Run the checker on included examples:

```powershell
python .\scripts\check_s7_awl.py .\examples\minimal_vending.awl
```

If you edit `SKILL.md`, keep it concise and reusable. Project-specific case notes belong in examples or issue discussions unless they generalize into a rule.

## Case Reports

When reporting an S7_200 Simulation or Micro/WIN problem, include:

- CPU model and expansion modules, or say how you inferred them.
- Import route: `Paste Program Block (OB1)` or `Load Program`.
- Exact error text.
- Whether the code was copied from Micro/WIN STL view or generated.
- A minimal AWL/STL snippet when possible.
- Observed I/O and memory monitor values.

## Safety

This project is for engineering workflow assistance and simulation support. Always validate logic against the actual machine requirements and safe commissioning practices before using any PLC logic on real equipment.
