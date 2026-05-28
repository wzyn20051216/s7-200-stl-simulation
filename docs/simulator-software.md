# Simulator Software Policy

This project intentionally does not distribute simulator binaries.

## Why

Many S7-200 classroom toolchains use old Windows binaries, localized executables, runtime DLLs, or mirrored ZIP archives. Their redistribution status is often unclear. Even when the software is easy to find online, that does not mean an open-source repository may legally mirror it.

To keep this project sustainable, repository contents are limited to:

- the Codex skill
- workflow documentation
- static checking scripts
- public examples
- CI and contribution files

## Recommended User Setup

Users should obtain the simulator and Micro/WIN tools through legal channels available to them, then keep the binaries outside this repository.

Suggested local layout:

```text
tools/
  s7-200-simulation/
    S7_200.exe
    S7_200_cn.exe
```

Do not commit the `tools/` directory if it contains proprietary binaries.

## How To Record Tooling Without Redistributing It

For each project, create a local note such as:

```text
Simulator: S7_200 Simulation Chinese localized build
Micro/WIN: Step 7 Micro/WIN V4.0
CPU used: inferred or documented CPU
Expansion modules: inferred or documented modules
Import route: Paste Program Block (OB1)
Simulator SHA256: <hash if available>
Redistribution: user-provided binary, not included
```

## If You Have Redistribution Rights

If a maintainer has verified that a simulator binary may be redistributed:

1. Do not commit it directly to the repository.
2. Attach it to a GitHub Release.
3. Include license/permission evidence in the release notes.
4. Include SHA256 checksums.
5. State whether it is official, localized, mirrored, or modified.

Example release note:

```text
Asset: s7-200-simulation-x.y.z.zip
Source: <official or permissioned source>
License/permission: <summary>
SHA256: <hash>
Notes: <official/localized/unmodified/etc.>
```

## Checksums

You can compute a SHA256 checksum on Windows with:

```powershell
Get-FileHash -LiteralPath ".\S7_200.exe" -Algorithm SHA256
```

Checksums help users verify they are running the same binary, but a checksum is not a license.
