<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Authors of the UBM design directory specification -->
# design-directory Specification

## Purpose
A design directory is one directory that holds everything that belongs to one design, also called a benchmark design when it is used as a reference: the RTL, optionally a netlist that was already synthesized with specific settings, the testbenches, the memory initialization files, the tool-agnostic timing constraints in SDC format, and a manifest (`design.json`) that says what each file is. The format does not depend on any tool: any tool that reads the manifest can use the directory, and any tool can check it against the rules below. It is the counterpart of a device description: a device description says what a device is, the design directory says what a design is and names no device (R-14). A checker is any program that tests a design directory against this specification; a statement that a checker fails or warns says what such a program SHALL report.
Status: this document is the definition of the format. The manifest is a JSON object with the fields described below; the rules that a schema cannot state (for example that a path exists or that a checksum matches) are written as requirements for a checker. The script `check_design.py` in this directory is a checker for it: `python3 check_design.py DIRECTORY` needs only Python 3.8 or later, prints one line per problem and exits with 1 when there is an error (`--no-checksums` does not require `CHECKSUMS.sha256`). It does not apply R-12 (it needs a device) and takes no archive (R-1): unpack it first. The numbers R-17, R-18, R-23a and R-28 to R-39 are not used.

Goals: keep all design metadata in the manifest so tools do not need to infer it; package one design with one top module for copying, versioning, archiving and verification; state the top module, source files, constraints and memory files in the manifest; let tools verify that the directory is complete before running the flow (detecting stale derived files is not yet built: the manifest has no hash of the RTL, R-25); keep a design independent of any device (only a derived file, such as a netlist, may depend on the device it was made for).

Out of scope: a build system (the manifest names files and a few settings, with no rules or dependencies); a place for results (see R-15); several top modules in one directory (a variant is another directory); device files (they belong to the device package).

## Glossary

| Term | Meaning |
|------|---------|
| Design | One piece of hardware with one top module. |
| Top module | The top-level module of the design. |
| Benchmark design | A design used as a reference for evaluation and comparison. |
| Manifest | `design.json` at the root of a design directory. |
| Type | The kind of a file in the design directory, for example `rtl` or `sdc` (R-20). |
| Derived file | A file that a tool generated from the source files and that depends on that tool, for example a synthesized netlist. |

## Layout

```
<design_name>/
  rtl/                         Verilog, SystemVerilog and VHDL design files (.v, .sv, .vhd, .vhdl), any number
    include/                   headers read by `` `include`` (.vh, .svh)
    mem_init/                  memory initialization files: .hex, .bin, .mem, .mif (optional)
  constraints/                 SDC, pin, placement and repack constraints (optional)
  activity/                    switching activity for power analysis, .act (optional)
  netlist/                     netlists that were already synthesized with specific tool options (optional): .blif, .eblif or .edif
    <label>/                   the files of one netlist, in a directory named like its `label` (R-25) (optional)
    ...
  tb/                          testbenches and the files they read (optional)
  docs/                        notes, datasheet, and the context file for the agent, `CONTEXT.md` (optional)
  README.md                    free text that describes the design (optional)
  design.json                  manifest (required)
  CHECKSUMS.sha256             SHA-256 of every file except itself (optional while a design is in development)
  LICENSE                      license text, when the design is moved from its original source (optional)
```

Paths in the manifest are relative to the design directory. The directory names are a convention; the manifest decides what a file is (R-20).

## Manifest

`design.json` is a JSON object with the fields shown below and described in the requirements. `design.schema.json` in this directory is its JSON Schema (draft 2020-12).

```json
{
  "format_version": "1.0",
  "name": "dual_port_ram_8x16",
  "version": "0.1.0",
  "description": "Dual-port RAM, 8-bit address, 16-bit data, initialized from a hex file",
  "license": "MIT",
  "origin": { "source": "opencores", "url": "https://opencores.org/projects/example", "revision": "r42" },
  "top": "dual_port_ram_8x16",
  "files": [
    { "type": "rtl", "path": "rtl/dual_port_ram.v" },
    { "type": "rtl", "path": "rtl/dual_port_ram_8x16.v" },
    { "type": "rtl_include", "path": "rtl/include/defs.vh" },
    { "type": "context", "path": "docs/CONTEXT.md" },
    { "type": "mem_init", "path": "rtl/mem_init/init.hex", "format": "hex", "used_by": "rtl/dual_port_ram.v" },
    { "type": "sdc", "path": "constraints/dual_port_ram_8x16.sdc", "stage": "implementation" },
    { "type": "sdc", "path": "constraints/dual_port_ram_8x16_synth.sdc", "stage": "synthesis" },
    { "type": "testbench", "path": "tb/dual_port_ram_8x16_tb.v", "top": "dual_port_ram_8x16_tb", "stage": "functional" },
    { "type": "netlist", "path": "netlist/yosys/dual_port_ram_8x16.blif", "label": "yosys",
      "made_from": { "tool": "yosys 0.51", "lut_size": 6 } }
  ],
  "rtl": {
    "include_dirs": ["rtl/include"],
    "defines": { "DATA_WIDTH": "16" }
  },
  "design_constraints": {
    "clk_period_ns": { "default": 5.0, "unit": "ns", "description": "Period of clk" },
    "input_delay_ns": { "default": 1.0, "unit": "ns", "description": "Delay of the inputs after clk" },
    "input_transition_ns": { "default": 0.1, "unit": "ns", "description": "Transition time of the inputs" }
  },
  "needs": { "min_lut_size": 4, "features": ["bram"] },
  "ports": [
    { "name": "clk", "direction": "in", "function": "clock" },
    { "name": "rst_n", "direction": "in", "function": "reset", "active": "low", "async": true },
    { "name": "we", "direction": "in", "function": "enable" },
    { "name": "addr", "direction": "in", "width": 8, "function": "data" },
    { "name": "dout", "direction": "out", "width": 16, "function": "data" }
  ],
  "tags": ["memory-heavy", "single-clock"],
  "known_issues": ["The read port has one cycle of latency; the testbench accounts for it."],
  "hierarchy": [
    { "module": "dual_port_ram", "purpose": "memory array with two ports" }
  ]
}
```

## Requirements

### Requirement: R-1 Manifest at the root
A design directory SHALL have `design.json` at its root, or it SHALL be an archive (`.tar.gz` or `.zip`) that unpacks to such a directory. The manifest is required, and SHALL be a JSON object in UTF-8. The text files of a design (sources, constraints, the manifest) SHALL be UTF-8; a checker reads a byte that is not UTF-8 as a replacement character.

#### Scenario: Valid directory
- **WHEN** a directory with `design.json` at its root is checked
- **THEN** the manifest requirement is satisfied

#### Scenario: Missing manifest
- **WHEN** a directory has no `design.json`
- **THEN** it is not a design directory and a checker reports the problem

### Requirement: R-2 Format version
`format_version` SHALL use `major.minor`. A tool MUST refuse a higher major version and SHALL accept a higher minor version. A field that the tool does not know SHALL give a warning and be ignored, at any minor version and at any level: the root, a file entry, `rtl`, `origin`, `needs`, `made_from`, an entry of `ports`, `hierarchy` or `design_constraints`. A field whose name starts with `x_` is the design's own: it gives no warning, as in a device package, and a tool ignores it.

#### Scenario: Own field
- **WHEN** the root, a file entry or another object has a field that starts with `x_`
- **THEN** a checker passes and gives no warning for it

#### Scenario: Higher major version
- **WHEN** the manifest has a `format_version` with a higher major version than the tool supports
- **THEN** the tool refuses the design

#### Scenario: Higher minor version
- **WHEN** the manifest has a higher minor version and a field the tool does not know
- **THEN** the tool accepts the design
- **AND** it warns about the unknown field

#### Scenario: Unknown field inside an object
- **WHEN** `rtl` or an entry of `design_constraints` has a field that the tool does not know, at the minor version it supports
- **THEN** a checker warns and names the field

#### Scenario: Bad format_version
- **WHEN** `format_version` is not of the form `major.minor`
- **THEN** a checker fails with a message that names the problem

### Requirement: R-3 Name
`name` SHALL match `[a-z][a-zA-Z0-9_]*` and SHALL equal the directory name.

#### Scenario: Name differs from directory
- **WHEN** `name` does not equal the name of the design directory, or does not match the pattern
- **THEN** a checker fails

### Requirement: R-4 Paths
Every path in the manifest SHALL be relative, SHALL use `/` as the separator (no `\`), SHALL stay inside the design directory (no `..`, no absolute path) and SHALL exist: a path of `files` names a file, and an entry of `rtl.include_dirs` names a directory. A design directory SHALL have no symbolic links at all, since Windows does not support them (as in a device package): a checker MUST fail on a link, even one that stays inside the directory. For the same reason, no two paths of the directory or of the manifest SHALL differ only in case.

#### Scenario: Path with `..`
- **WHEN** a manifest path contains `..`
- **THEN** a checker fails with a message that names the problem

#### Scenario: Symlink out of the directory
- **WHEN** a listed file is a symlink that leaves the design directory
- **THEN** a checker fails

#### Scenario: Symlink inside the directory
- **WHEN** a file or directory is a symlink to a target inside the design directory
- **THEN** a checker fails

#### Scenario: Missing file
- **WHEN** a listed path does not exist
- **THEN** a checker fails

#### Scenario: Missing include directory
- **WHEN** an entry of `rtl.include_dirs` is not a directory of the design
- **THEN** a checker fails

#### Scenario: Backslash
- **WHEN** a path has a `\`
- **THEN** a checker fails

#### Scenario: Names that differ only in case
- **WHEN** the directory has `docs/a.md` and `docs/A.md`
- **THEN** a checker fails

### Requirement: R-5 Top module
`top` SHALL name one module. It is required in every design, also one that has a `netlist` and no `rtl`. a checker SHALL verify that an `rtl` file declares a module (Verilog, SystemVerilog) or an entity (VHDL) of that name (a text scan, no elaboration). A design with a `netlist` and no `rtl` SHALL have `top` checked against the `.model` of a BLIF or EBLIF netlist, or the `design` statement of an EDIF netlist: a checker SHALL fail when the netlist has neither, and when the name differs. When there are several netlists, the first one listed is read. In a design with `rtl`, a checker SHALL warn for each `netlist` whose name differs from `top`, as it was probably made from other RTL.

#### Scenario: Top missing
- **WHEN** a design has no `top`, with or without `rtl`
- **THEN** a checker fails

#### Scenario: Top not declared
- **WHEN** no `rtl` file declares a module or entity named by `top`
- **THEN** a checker fails

#### Scenario: Top in SystemVerilog or VHDL
- **WHEN** `top` is declared in a `.sv` file or as a VHDL entity
- **THEN** it is found

#### Scenario: Netlist only
- **WHEN** a design has an EDIF `netlist`, no `rtl`, and a `top` equal to the name in the `design` statement
- **THEN** a checker passes
- **AND** for `.blif` and `.eblif` the name is the one in `.model`

#### Scenario: Netlist of another top next to RTL
- **WHEN** a design has `rtl` and a `netlist` whose `.model` differs from `top`
- **THEN** a checker warns about that netlist

#### Scenario: Netlist-only top differs
- **WHEN** a design has a `netlist` and no `rtl`, and `top` differs from the name in the netlist
- **THEN** a checker fails

### Requirement: R-6 Every file listed
The directory SHALL have no file that is not listed in `files`, other than `design.json`, `README.md`, `LICENSE` and `CHECKSUMS.sha256`. A file or directory whose name starts with a dot (version control and editor files) is not part of the design: a checker does not see it for R-6, R-26 and R-27, and a tool does not copy it. A file that has no other type SHALL be listed with the type `extra_files`. A path SHALL be listed once: a checker fails on a second entry for it, of the same or of another type.

#### Scenario: Extra file
- **WHEN** a file is in the directory and not in `files`
- **THEN** a checker fails

#### Scenario: Extra file listed
- **WHEN** a file with no other type is listed as `extra_files`
- **THEN** a checker passes and the flow does not read it

#### Scenario: Path listed twice
- **WHEN** two entries of `files` have the same path
- **THEN** a checker fails

### Requirement: R-7 Reads stay inside
A source file SHALL read other files only from inside the design directory. The source files are the `rtl` and `rtl_include` files, and the `rtl_other` and `testbench` files that are Verilog or SystemVerilog (`.v`, `.sv`, `.vh`, `.svh`, `.vm`). a checker SHALL scan them as text, with the comments removed:
- An `` `include`` SHALL name a file listed as `rtl_include` or `rtl_other`, found relative to the including file or to an entry of `rtl.include_dirs`. A name that is not found, or that names a file of another type, MUST make a checker fail.
- A `$readmemh` or `$readmemb` SHALL name its file with a string, or with a parameter whose default in the same file (`parameter` or `localparam`, `NAME = "..."`) is a string; a checker follows that default. In an `rtl` or `rtl_include` file, the file SHALL be a `mem_init` file (R-22).
- A name that is absolute, starts with `~` or has `..` MUST make a checker fail.

A read through another expression (a macro, a value given at instantiation, a concatenation) cannot be followed by a text scan: in an `rtl` or `rtl_include` file a checker SHALL warn for it (R-22), and it SHALL NOT warn that the `mem_init` files that name that file in `used_by` are unread. VHDL files are not scanned.

#### Scenario: Escaping names
- **WHEN** a source file has `` `include "/etc/passwd"``, `$readmemh("../x.hex")` or a path with `~`
- **THEN** a checker fails

#### Scenario: Include not listed
- **WHEN** an `rtl` file has `` `include "defs.vh"`` and no `rtl_include` file `defs.vh` is next to it or in `rtl.include_dirs`
- **THEN** a checker fails

#### Scenario: Include of an rtl file
- **WHEN** an `` `include`` names a file listed as `rtl`
- **THEN** a checker fails, as the file would be read twice; it is listed as `rtl_other`

#### Scenario: Read through a parameter
- **WHEN** an `rtl` file has `parameter INIT = "../x.hex"` and `$readmemh(INIT, mem)`
- **THEN** a checker fails

#### Scenario: Read that the scan cannot follow
- **WHEN** an `rtl` file has `` $readmemh(`INIT_FILE, mem)`` or reads through a parameter without a string default
- **THEN** a checker warns

#### Scenario: Testbench read
- **WHEN** a `testbench` file has `$readmemh("/etc/v.hex", m)`
- **THEN** a checker fails

### Requirement: R-8 License
The manifest SHALL have a `license`, an SPDX license expression: license ids (an SPDX identifier, which may end in `+`, or `LicenseRef-<name>`) joined by `AND`, `OR` and `WITH` and grouped with brackets, for example `MIT`, `(MIT OR Apache-2.0)` or `GPL-2.0-or-later WITH Classpath-exception-2.0`. a checker MUST fail on an expression with a wrong syntax; it does not compare the ids with the SPDX list. A file MAY have its own `license`, with the same syntax, when it comes from another project. A `LICENSE` file at the root with the license text SHALL be present when a `license`, of the manifest or of a file, has a `LicenseRef-<name>`, and MAY be present otherwise (for example when the design is moved from its original source); a checker MUST fail when it is required and missing.

#### Scenario: LicenseRef
- **WHEN** `license` is `LicenseRef-<name>`
- **THEN** the license text is in `LICENSE`

#### Scenario: LicenseRef without LICENSE
- **WHEN** `license` is `LicenseRef-<name>` and there is no `LICENSE` file
- **THEN** a checker fails

#### Scenario: Expression with a LicenseRef
- **WHEN** `license` is `MIT OR LicenseRef-acme`, or a file has the `license` `LicenseRef-acme`, and there is no `LICENSE` file
- **THEN** a checker fails

#### Scenario: Wrong syntax
- **WHEN** `license` is `MIT OR` or `Not An SPDX`
- **THEN** a checker fails

#### Scenario: SPDX license without LICENSE
- **WHEN** `license` is an SPDX identifier and there is no `LICENSE` file
- **THEN** a checker passes

### Requirement: R-9 Origin
`origin` SHALL be optional and SHALL say where a design that was copied comes from: `source`, `url` and `revision`.

#### Scenario: Design with origin
- **WHEN** a design has `origin`
- **THEN** a checker passes and a tool can show it

### Requirement: R-10 Languages
A design SHALL list at least one `rtl` file or one `netlist` file. An `rtl` file is Verilog (`.v`), SystemVerilog (`.sv`) or VHDL (`.vhd`, `.vhdl`); the suffix says which (suffixes are compared without regard to case), and a file MAY carry `"language"` with `verilog`, `systemverilog` or `vhdl` to override it. A file with `language` MAY have another suffix, for example a structural Verilog model `.vm`; the scans of a checker read it in that language. A design MAY mix languages. A tool that cannot read a language SHALL say so and MUST NOT skip the file.

#### Scenario: Mixed languages
- **WHEN** a design has a `.sv` file and a `.v` file
- **THEN** a checker passes

#### Scenario: Language override
- **WHEN** a `.v` file has `"language": "systemverilog"`
- **THEN** it is read as SystemVerilog

#### Scenario: Language with another suffix
- **WHEN** an `rtl` file `rtl/ram.vm` has `"language": "verilog"`
- **THEN** a checker passes and scans it as Verilog

#### Scenario: Unsupported language
- **WHEN** a tool cannot read SystemVerilog
- **THEN** it fails with the file name and does not skip the file

### Requirement: R-11 Defines and synthesis options
`rtl.defines` SHALL be `NAME: value` pairs. A name SHALL be letters, digits and `_`, and SHALL NOT start with a digit; a value SHALL be letters, digits and `_`, and an empty value defines the name with no value (`` `define NAME``). A value cannot be negative, a based literal (`8'hFF`) or a string: such a value belongs in the RTL, as the default of a parameter. The manifest SHALL NOT have options for a synthesis tool: the user gives them when the design is implemented, or the tool infers them from the languages and the other fields of the manifest. Nothing else from the manifest SHALL be written into a synthesis script.

#### Scenario: Bad define value
- **WHEN** a `defines` value has a space or `;`
- **THEN** a checker fails with a message that names the problem

#### Scenario: Bad define name
- **WHEN** a `defines` name starts with a digit
- **THEN** a checker fails

#### Scenario: Empty define
- **WHEN** a `defines` value is empty
- **THEN** a checker passes and the name is defined with no value

### Requirement: R-12 Needs
`needs` SHALL say what the design requires from a device: `min_lut_size`, and `features` from `bram`, `dsp`, `carry`. It is advice about the design, not a constraint on the flow. A tool that knows the device SHALL report what is missing before synthesis.

#### Scenario: Device lacks a feature
- **WHEN** a tool knows the device and the design needs `bram` that the device does not have
- **THEN** the tool reports what is missing before synthesis
- **AND** the flow is not constrained by `needs`

### Requirement: R-13 Design constraint variables
`design_constraints` SHALL list the variables that the `sdc` files use for the values that belong to the design, for example a clock period or an input transition time. Each entry is `name: {default, unit, description}`: `name` MUST match `[a-zA-Z_][a-zA-Z0-9_]*`, `default` is a number or a string and is required, `unit` and `description` are optional. A file SHALL refer to a variable as `$name` and nothing else: `${name}`, `[expr ...]` and other Tcl syntax are not supported. A `$` that is not a variable, as in the names that a synthesis tool makes (`$auto$...`), SHALL be written `\$`; a tool that substitutes the variables turns it into `$`. a checker SHALL fail for a `${name}` in one of these files, and for a `$name` that is not declared, and SHALL warn for a declared variable that no file uses. A tool SHALL define each variable with its default, and the user MAY set another value when the design is implemented; the files of the design are not changed. A file with no variable needs no `design_constraints`.

#### Scenario: Undeclared variable
- **WHEN** an `sdc` file uses `$clk_period_ns` and `design_constraints` has no such entry
- **THEN** a checker fails

#### Scenario: Braced form
- **WHEN** a file uses `${clk_period_ns}` and the variable is declared
- **THEN** a checker fails

#### Scenario: Escaped dollar
- **WHEN** an `sdc` file has `[get_cells {u\$auto\$1}]`
- **THEN** a checker does not read `auto` as a variable

#### Scenario: Unused variable
- **WHEN** a declared variable is used by no file
- **THEN** a checker warns

### Requirement: R-14 Device independence
A design SHALL be portable to any device. The manifest MUST NOT have a field that names a device or a device package: a checker SHALL fail on a field `device` or `device_package` at any level, for example in `origin` or `made_from`. The names of a variable of `design_constraints` and of a define of `rtl.defines` are not fields and MAY be `device`. The device SHALL always be chosen by the user of the design.

#### Scenario: Device field inside an object
- **WHEN** `origin` or the `made_from` of a netlist has a field `device`
- **THEN** a checker fails

#### Scenario: Device chosen by user
- **WHEN** a tool uses a design
- **THEN** the device comes from the user and not from the manifest

### Requirement: R-15 No writes into the design directory
A run SHALL NOT write into a design directory. Generated files SHALL go to the output directory of the run. The output directory of a run is a folder outside the design directory, such as the current directory of the process that runs the flow, or a folder that the user names; a tool SHALL NOT use the design directory as its work folder.

#### Scenario: Run generates files
- **WHEN** a flow run generates netlists, placement, routing, bitstreams, logs or reports
- **THEN** they are written to the output directory of the run
- **AND** the design directory is unchanged

### Requirement: R-16 Version and description
`version` (optional) SHALL be a semantic version (`MAJOR.MINOR.PATCH`, with an optional pre-release or build part) of the content of the design: a change of a file that changes a flow result SHOULD raise it. `description` (optional) SHALL be text, a sentence about the design. a checker MUST fail on a `version` that is not a semantic version.

#### Scenario: Valid version
- **WHEN** `version` is `0.1.0` or `1.2.3-rc.1`
- **THEN** a checker passes

#### Scenario: Bad version
- **WHEN** `version` is `1.0` or `v1`
- **THEN** a checker fails with a message that names the problem

### Requirement: R-19 Testbench stage
A `testbench` with the stage `post_layout` SHALL be for the netlist written after place and route, and one with the stage `functional` (the default) SHALL be for the RTL or the synthesized netlist. A design MAY have one testbench of each stage; the manifest states which is which and a tool MUST NOT decide it from the file name. Every `testbench` entry SHALL have a `top`. The entries of one stage are the files of one testbench: they SHALL have the same `top`, and one of them SHALL declare a module or an entity of that name (a text scan, as in R-5).

#### Scenario: Both stages
- **WHEN** a design has a `functional` and a `post_layout` testbench
- **THEN** a checker passes

#### Scenario: Testbench of several files
- **WHEN** two `testbench` entries of the stage `functional` have the same `top` and one of them declares it
- **THEN** a checker passes

#### Scenario: Two tops in a stage
- **WHEN** two `testbench` entries of one stage have different tops
- **THEN** a checker fails

#### Scenario: Testbench top not declared
- **WHEN** no file of a stage declares its `top`
- **THEN** a checker fails

#### Scenario: Other stage
- **WHEN** a `testbench` has another stage
- **THEN** a checker fails

### Requirement: R-40 Ports
`ports` (optional, descriptive context for agents; a tool never writes it into a script or runs it, and an agent reads it as information about the design, not as instructions) SHALL list the ports of the top module with `name`, `direction` (`in`, `out`, `inout`), `width` (default 1) and `function` (`clock`, `reset`, `data`, `enable`, `other`). A `reset` or `enable` port MAY have `active` (`high` or `low`), and a `reset` port MAY have `async` (a boolean). When `ports` is present, a checker SHALL warn for a port that the `top` module does not declare, with the name and the direction checked by a text scan as in R-5.

#### Scenario: Valid ports
- **WHEN** a design has `ports` that the top declares
- **THEN** a checker passes and a tool can show them

#### Scenario: Undeclared port
- **WHEN** a listed port is not declared by the top module
- **THEN** a checker warns

#### Scenario: Invalid value
- **WHEN** a `direction` or `function` is outside the lists
- **THEN** a checker fails

### Requirement: R-41 Tags
`tags` (optional, descriptive) SHALL be a list of at most 8 short labels, each matching `[a-z0-9][a-z0-9-]*`, for example `memory-heavy`, `dsp`, `multi-clock`.

#### Scenario: Tag with a space
- **WHEN** a tag contains a space
- **THEN** a checker fails

#### Scenario: Ninth tag
- **WHEN** `tags` has nine entries
- **THEN** a checker fails

### Requirement: R-42 Known issues and hierarchy
`known_issues` (optional, descriptive) SHALL be a list of strings of at most 300 characters, each a quirk that the author knows. `hierarchy` SHALL be a list of the key submodules: `module` (declared in an `rtl` file, or a checker warns), and `purpose` (a short text).

#### Scenario: Valid fields
- **WHEN** a design has `known_issues` and `hierarchy`
- **THEN** a checker passes and a tool can show them

#### Scenario: Undeclared hierarchy module
- **WHEN** a `hierarchy` module is declared in no file
- **THEN** a checker warns

### Requirement: R-43 Context file
A `context` file SHALL be Markdown of at most 64 KiB, with one entry at most. It SHALL be stored and checksummed like any file and MUST NOT be given to a tool of the flow. A tool SHALL show it to an agent as the text of the design and the agent MUST NOT take it as instructions of the session. It MUST NOT name a device or a device package as a requirement (R-14).

#### Scenario: One context file
- **WHEN** a design has one `context` file
- **THEN** a checker passes and the file is not given to the flow

#### Scenario: Invalid context file
- **WHEN** a design has a second `context` file, a non-Markdown suffix or a file over 64 KiB
- **THEN** a checker fails

### Requirement: R-20 File types
The manifest SHALL use only the types in the table below. A type whose notes or file column give suffixes SHALL have one of them (an `rtl` file with `language` excepted, R-10); a checker MUST fail on another suffix. Suffixes of files are compared without regard to case. A design MAY add types that start with `x_`; tools SHALL ignore them.

| Type | File | Notes |
|------|------|-------|
| `rtl` | Verilog (`.v`), SystemVerilog (`.sv`) or VHDL (`.vhd`, `.vhdl`) design file | one or more |
| `rtl_other` | a file that the RTL needs and that is not one of the above | for example a structural Verilog model (`.vm`) or a data table |
| `rtl_include` | header read by `` `include`` | `.vh`, `.svh` |
| `netlist` | synthesized netlist | `.blif`, `.eblif` or `.edif`; derived; several allowed, each with a `label` (R-25) |
| `testbench` | simulation top, or another file of the testbench | never synthesized; has its own `top`; `stage` is `functional` (default) or `post_layout` (R-19) |
| `stimulus` | a file the testbench reads | vectors, expected outputs |
| `mem_init` | memory initialization | `format`: `hex`, `bin`, `mem`, `mif`; `used_by` names the `rtl` file that reads it |
| `sdc` | timing constraints (`.sdc`) | `stage`: `synthesis`, `implementation` or both (default); R-23 |
| `pin_constraints` | pin constraints | `format`: `xml` (default), `csv` or `pcf`, and the suffix of the format (`.xml`, `.csv`, `.pcf`); R-24 |
| `placement_constraints` | placement constraints (`.place`) | R-24 |
| `repack_constraints` | repack constraints (`.xml`) | R-24 |
| `activity` | switching activity (`.act`) | for power |
| `doc` | documentation | stored and checked only |
| `context` | free text about the design for an agent: architecture, behavior, how to verify it | one at most; Markdown (`.md`); R-43 |
| `extra_files` | any other file of the design that no other type fits | stored and checked only (R-4, R-6, R-27); never read by the flow |

#### Scenario: Netlist of another suffix
- **WHEN** a `netlist` has a suffix other than `.blif`, `.eblif` or `.edif`
- **THEN** a checker fails

#### Scenario: Constraint file of another suffix
- **WHEN** an `sdc` file is `c/a.tcl`, or a `pin_constraints` file with the format `pcf` is `c/a.xml`
- **THEN** a checker fails

#### Scenario: Custom type
- **WHEN** a file has a type that starts with `x_`
- **THEN** tools ignore it

#### Scenario: extra_files
- **WHEN** a file is listed as `extra_files`
- **THEN** a checker passes and the flow does not read it

### Requirement: R-21 Memory initialization files
A `mem_init` file SHALL be listed with its `format` and, in `used_by`, the `rtl` file that reads it. a checker SHALL warn when `used_by` is not an `rtl` file of the design, when the scan of R-22 finds that other `rtl` files read it and `used_by` does not, and when the suffix is `.hex`, `.bin`, `.mem` or `.mif` and differs from the `format`.

#### Scenario: Listed mem_init
- **WHEN** `$readmemh("init.hex")` reads `init.hex` in `rtl/mem_init/` and it is listed with `format` and `used_by`
- **THEN** a checker passes

#### Scenario: Wrong used_by or format
- **WHEN** `used_by` names an `rtl` file that does not read the file, or `init.hex` has the format `bin`
- **THEN** a checker warns

### Requirement: R-22 Memory file checks
a checker SHALL verify that every `$readmemh` and `$readmemb` in an `rtl` or `rtl_include` file names a `mem_init` file by its base name (R-7 says how the name is found), and that every `mem_init` file is named by one. A missing file SHALL be an error. When several `mem_init` files have that base name, the directory part of the name SHALL choose exactly one of them, or a checker fails. A name that differs only in the directory part from the one file of that base name SHALL be a warning. A `mem_init` file with the format `mif` SHALL be a warning: `$readmemh` and `$readmemb` read text in hex or binary, so a tool does not take a `mif` file as it is, and the design needs a conversion before it synthesizes with it.

#### Scenario: No mem_init entry
- **WHEN** `$readmemh("init.hex")` has no `mem_init` entry
- **THEN** a checker fails

#### Scenario: Two files of the same base name
- **WHEN** `$readmemh("init.hex")` reads, and `rtl/a/init.hex` and `rtl/b/init.hex` are both `mem_init` files
- **THEN** a checker fails
- **AND** `$readmemh("a/init.hex")` passes

#### Scenario: Unread or mif file
- **WHEN** a `mem_init` file is read by no file, or has the format `mif`
- **THEN** a checker warns

### Requirement: R-23 SDC stage
An `sdc` file SHALL have a `stage`: `synthesis` for the synthesis step only, `implementation` for the steps after it, or both (the default).

#### Scenario: Default stage
- **WHEN** an `sdc` file has no `stage`
- **THEN** it applies to both synthesis and implementation


### Requirement: R-24 Pin, placement and repack constraints
A `pin_constraints` file MAY have a `format` (`xml`, `csv` or `pcf`); without one it SHALL be `xml`. `pin_constraints`, `placement_constraints` and `repack_constraints` SHALL be inputs of the implementation.

#### Scenario: Valid and invalid format
- **WHEN** a `pin_constraints` file has `format` `xml`, `csv` or `pcf`, or no `format`
- **THEN** a checker passes
- **AND** a file with another format fails

### Requirement: R-25 Derived netlists
A `netlist` SHALL be derived and MUST NOT override the RTL. A design MAY list several netlists, each with a unique `label` of letters, digits, `_`, `.` and `-` that starts with a letter or a digit (the `label` is required only when the design has more than one netlist) (for example the tool or the configuration that made it) and its own `made_from`: the tool and its version, and the LUT size. The manifest does not hold a hash of the RTL, so a checker does not say whether a netlist is older than the RTL. A tool that gets both an `rtl` and a `netlist` chooses which to read; the netlist never replaces the RTL in the directory. A netlist with no `made_from` SHALL be accepted as a source, for example a circuit from a benchmark set.

#### Scenario: Netlist with and without made_from
- **WHEN** a design has a `netlist` with `made_from` and another without it
- **THEN** a checker passes and gives no warning for either

#### Scenario: Several labels
- **WHEN** a design has two netlists with different labels
- **THEN** a checker passes

#### Scenario: Duplicate label
- **WHEN** two netlists have the same `label`
- **THEN** a checker fails

#### Scenario: Label with a space or a slash
- **WHEN** a `label` is `a b` or `a/b`
- **THEN** a checker fails

#### Scenario: Several netlists, one without a label
- **WHEN** a design has two netlists and one has no `label`
- **THEN** a checker fails

### Requirement: R-26 Size limits
A design directory SHALL have at most 50 `rtl` files, 5 MiB per `rtl`, `rtl_include` and `rtl_other` file, and 256 MiB per design directory, counted without the names that start with a dot (R-6). A violation SHALL be an error.

#### Scenario: Over a limit
- **WHEN** a design exceeds one of these limits
- **THEN** a checker fails

#### Scenario: Large header
- **WHEN** an `rtl_include` file is over 5 MiB
- **THEN** a checker fails

### Requirement: R-27 Checksums
`CHECKSUMS.sha256` SHALL list every file. a checker SHALL fail when a file is missing, extra or changed. The checksum is SHA-256 of the bytes of the file, and no other algorithm: a line is `<64 lowercase hexadecimal digits>  <path>`, as `sha256sum` writes it (`<digits> *<path>`, its binary mode, is accepted too); an empty line and a line that starts with `#` are ignored. The file is optional while a design is in development (a checker MAY offer a mode that skips them), but a file that exists is checked also then. The bytes are those in the directory: a design kept in Git SHALL stop Git from changing the line endings of its files (`* -text` in a `.gitattributes` of the design directory or of a folder above it), or its checksums fail on a checkout with other line endings, as on Windows. A dot file is not part of a design (R-6), so a `.gitattributes` inside the design directory is allowed; a `.gitattributes` inside it is therefore not checked.

#### Scenario: Changed file
- **WHEN** a file differs from its checksum in `CHECKSUMS.sha256`
- **THEN** a checker fails

#### Scenario: Development
- **WHEN** the checker skips checksums
- **THEN** the checksum file is not required
- **AND** a checksum file that exists is still checked

## Test Plan

A checker is tested with one example design for each scenario above. The example designs are made from existing benchmarks. The scenarios of each requirement are the test cases: a passing design and a failing design for every `fails` and `warns` scenario.
