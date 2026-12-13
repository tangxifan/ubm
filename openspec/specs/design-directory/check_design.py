#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Authors of the UBM design directory specification
"""Check a design directory against spec.md of this directory.

    python3 check_design.py DIRECTORY [--no-checksums]

One line is printed for each problem, and the exit status is 1 when there is an error. The script
needs Python 3.8 or later and no other package. It validates design.json against
design.schema.json (next to this file), then applies the rules that a schema cannot state: the
name, the paths, the top, the files that are listed, the reads of the RTL, the variables of the
constraints, the memory files, the labels, the limits and the checksums. It reads text only (a
scan, no elaboration) and writes nothing (R-15).

A problem is an error or a warning. A design passes when it has no error.
"""

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Dict, Iterable, List, NamedTuple, Optional, Set

# The format that this checker reads (R-2)
SUPPORTED_MAJOR = 1
SUPPORTED_MINOR = 0

# R-26
MAX_RTL_FILES = 50
MAX_SOURCE_BYTES = 5 << 20
MAX_DIRECTORY_BYTES = 256 << 20
# R-43
MAX_CONTEXT_BYTES = 64 << 10

# Files that need no entry in `files` (R-6)
UNLISTED = ("design.json", "README.md", "LICENSE", "CHECKSUMS.sha256")
CHECKSUMS = "CHECKSUMS.sha256"

SCHEMA_FILE = Path(__file__).with_name("design.schema.json")

# The fields of a file entry that this format knows (R-20 and the table of its notes)
_FILE_FIELDS = {
    "type",
    "path",
    "license",
    "language",
    "label",
    "made_from",
    "top",
    "stage",
    "format",
    "used_by",
}

# The fields of the objects inside the manifest that this format knows (R-2)
_NESTED_FIELDS = {
    "rtl": {"include_dirs", "defines"},
    "origin": {"source", "url", "revision"},
    "needs": {"min_lut_size", "features"},
    "made_from": {"tool", "lut_size"},
    "ports": {"name", "direction", "width", "function", "active", "async"},
    "hierarchy": {"module", "purpose"},
    "design_constraints": {"default", "unit", "description"},
}

# The fields that would name a device (R-14)
_DEVICE_FIELDS = ("device", "device_package")

_RTL_LIKE = ("rtl", "rtl_include")
# The files that may read other files, scanned for R-7 when they are Verilog or SystemVerilog
_SCANNED = ("rtl", "rtl_include", "rtl_other", "testbench")
# The types that an `include may name (R-7)
_INCLUDABLE = ("rtl_include", "rtl_other")
_VERILOG_SUFFIXES = (".v", ".sv", ".vh", ".svh", ".vm")
# The suffix that each format of a mem_init file has, when it has one of these (R-21)
_MEM_SUFFIXES = {".hex": "hex", ".bin": "bin", ".mem": "mem", ".mif": "mif"}


class Problem(NamedTuple):
    """One line of the answer of a check"""

    level: str  # "error" or "warning"
    rule: str  # R-n
    where: str  # a file, or a field of the manifest
    message: str

    def __str__(self):
        where = "%s: " % self.where if self.where else ""
        return "%s: %s: %s%s" % (self.level, self.rule, where, self.message)


def errors_of(problems: Iterable[Problem]) -> List[Problem]:
    return [p for p in problems if p.level == "error"]


def warnings_of(problems: Iterable[Problem]) -> List[Problem]:
    return [p for p in problems if p.level == "warning"]


# The manifest and the schema ---------------------------------------------------------------------


def load_schema() -> dict:
    return json.loads(SCHEMA_FILE.read_text(encoding="utf-8"))


# A validator of JSON Schema (the subset that design.schema.json uses) ---------------------------
#
# It stands in for the package jsonschema, so that the script needs no other package. An error has
# the fields of a jsonschema error that the messages below use.


class _Error:
    def __init__(self, validator, value, instance, message, path):
        self.validator = validator
        self.validator_value = value
        self.instance = instance
        self.message = message
        self.absolute_path = list(path)
        self.schema = None


def _is_type(value, name) -> bool:
    if name == "object":
        return isinstance(value, dict)
    if name == "array":
        return isinstance(value, list)
    if name == "string":
        return isinstance(value, str)
    if name == "boolean":
        return isinstance(value, bool)
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool) or (
            isinstance(value, float) and value.is_integer()
        )
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if name == "null":
        return value is None
    return False


def _equal(a, b) -> bool:
    if isinstance(a, bool) != isinstance(b, bool):
        return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_equal(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_equal(a[k], b[k]) for k in a)
    return a == b


def _resolve(root, ref: str):
    node = root
    for part in ref.lstrip("#/").split("/"):
        node = node[part]
    return node


def _validate(root, schema, instance, path):
    """Yield the errors of instance against schema"""
    if schema is True or schema == {}:
        return
    if schema is False:
        yield _Error("false", False, instance, "False schema does not allow %r" % (instance,), path)
        return
    if "$ref" in schema:
        yield from _validate(root, _resolve(root, schema["$ref"]), instance, path)
    if "type" in schema:
        names = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(_is_type(instance, n) for n in names):
            yield _Error(
                "type", schema["type"], instance, "%r is not of type %s" % (
                    instance, ", ".join(repr(n) for n in names)), path)
            return
    if "const" in schema and not _equal(instance, schema["const"]):
        yield _Error("const", schema["const"], instance,
                     "%r was expected" % (schema["const"],), path)
    if "enum" in schema and not any(_equal(instance, v) for v in schema["enum"]):
        yield _Error("enum", schema["enum"], instance,
                     "%r is not one of %r" % (instance, schema["enum"]), path)
    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            yield _Error("minLength", schema["minLength"], instance,
                         "%r is too short" % (instance,), path)
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            yield _Error("maxLength", schema["maxLength"], instance,
                         "%r is too long" % (instance,), path)
        if "pattern" in schema and not re.search(schema["pattern"], instance):
            yield _Error("pattern", schema["pattern"], instance,
                         "%r does not match %r" % (instance, schema["pattern"]), path)
    if _is_type(instance, "number") and "minimum" in schema and instance < schema["minimum"]:
        yield _Error("minimum", schema["minimum"], instance,
                     "%r is less than the minimum of %r" % (instance, schema["minimum"]), path)
    if isinstance(instance, dict):
        for name in schema.get("required", []):
            if name not in instance:
                yield _Error("required", schema["required"], instance,
                             "%r is a required property" % name, path)
        for name, sub in schema.get("properties", {}).items():
            if name in instance:
                yield from _validate(root, sub, instance[name], path + [name])
        extra = schema.get("additionalProperties")
        if extra is not None:
            known = set(schema.get("properties", {}))
            for name in instance:
                if name not in known:
                    yield from _validate(root, extra, instance[name], path + [name])
        if "propertyNames" in schema:
            for name in instance:
                for error in _validate(root, schema["propertyNames"], name, path):
                    yield error
    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            yield _Error("minItems", schema["minItems"], instance, "%r is too short" % (instance,), path)
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            yield _Error("maxItems", schema["maxItems"], instance, "%r is too long" % (instance,), path)
        if schema.get("uniqueItems"):
            for n, item in enumerate(instance):
                if any(_equal(item, other) for other in instance[:n]):
                    yield _Error("uniqueItems", True, instance,
                                 "%r has non-unique elements" % (instance,), path)
                    break
        if "items" in schema:
            for n, item in enumerate(instance):
                yield from _validate(root, schema["items"], item, path + [n])
        if "contains" in schema:
            matching = sum(
                1
                for item in instance
                if not any(True for _ in _validate(root, schema["contains"], item, path))
            )
            low = schema.get("minContains", 1)
            if matching < low:
                error = _Error(
                    "contains" if matching == 0 else "minContains",
                    schema["contains"],
                    instance,
                    "%r does not contain items matching the given schema" % (instance,),
                    path,
                )
                error.schema = schema
                yield error
            if "maxContains" in schema and matching > schema["maxContains"]:
                error = _Error(
                    "maxContains",
                    schema["maxContains"],
                    instance,
                    "Too many items match the given schema (expected at most %d)"
                    % schema["maxContains"],
                    path,
                )
                error.schema = schema
                yield error
    if "allOf" in schema:
        for sub in schema["allOf"]:
            yield from _validate(root, sub, instance, path)
    if "anyOf" in schema:
        if all(any(True for _ in _validate(root, sub, instance, path)) for sub in schema["anyOf"]):
            yield _Error("anyOf", schema["anyOf"], instance,
                         "%r is not valid under any of the given schemas" % (instance,), path)
    if "not" in schema and not any(True for _ in _validate(root, schema["not"], instance, path)):
        yield _Error("not", schema["not"], instance,
                     "%r should not be valid under %r" % (instance, schema["not"]), path)
    if "if" in schema:
        if not any(True for _ in _validate(root, schema["if"], instance, path)):
            if "then" in schema:
                yield from _validate(root, schema["then"], instance, path)
        elif "else" in schema:
            yield from _validate(root, schema["else"], instance, path)


_TOP_LEVEL_RULES = {
    "format_version": "R-2",
    "name": "R-3",
    "license": "R-8",
    "origin": "R-9",
    "top": "R-5",
    "rtl": "R-11",
    "design_constraints": "R-13",
    "needs": "R-12",
    "ports": "R-40",
    "tags": "R-41",
    "known_issues": "R-42",
    "hierarchy": "R-42",
    "files": "R-10",
    "version": "R-16",
    "description": "R-10",
}

_TYPE_RULES = {
    "rtl": "R-10",
    "rtl_include": "R-10",
    "netlist": "R-20",
    "testbench": "R-19",
    "mem_init": "R-21",
    "sdc": "R-23",
    "pin_constraints": "R-24",
    "placement_constraints": "R-24",
    "repack_constraints": "R-24",
    "activity": "R-20",
    "context": "R-43",
}


def _where(path) -> str:
    text = ""
    for part in path:
        text += "[%d]" % part if isinstance(part, int) else ("." if text else "") + str(part)
    return text


def _schema_rule(error, manifest) -> str:
    """The rule of design-directory that a failure of the schema belongs to"""
    path = list(error.absolute_path)
    if not path:
        if error.validator == "required":
            missing = re.match(r"'(.+?)' is a required property", error.message)
            return _TOP_LEVEL_RULES.get(missing.group(1), "R-2") if missing else "R-2"
        return "R-14"  # the only rule of the root of the schema is the device fields
    head = path[0]
    if head != "files":
        return _TOP_LEVEL_RULES.get(head, "R-2")
    if len(path) == 1:
        if error.validator in ("maxContains", "contains") and "context" in str(error.schema):
            return "R-43"
        return "R-10"
    entry = {}
    try:
        entry = manifest["files"][path[1]]
    except (KeyError, IndexError, TypeError):
        pass
    kind = entry.get("type") if isinstance(entry, dict) else None
    field = path[2] if len(path) > 2 else None
    if field == "path":
        if _is_suffix_pattern(error):
            return _TYPE_RULES.get(kind, "R-20")
        return "R-4"
    if field == "type":
        return "R-20"
    if field == "label" or field == "made_from":
        return "R-25"
    if field in ("format", "used_by") and kind == "mem_init":
        return "R-21"
    if field == "format" and kind == "pin_constraints":
        return "R-24"
    if field == "stage":
        return "R-19" if kind == "testbench" else "R-23"
    if field == "language":
        return "R-10"
    if error.validator == "required":
        missing = re.match(r"'(.+?)' is a required property", error.message)
        if missing and missing.group(1) == "label":
            return "R-25"
        if missing and missing.group(1) in ("format", "used_by"):
            return "R-21"
        if missing and missing.group(1) == "top":
            return "R-19"
    return _TYPE_RULES.get(kind, "R-20")


def _is_suffix_pattern(error) -> bool:
    """A failure of one of the patterns of suffixes of the schema (\\.(v|sv)$ and the like)"""
    return error.validator == "pattern" and str(error.validator_value).startswith("\\.(")


def _schema_message(error, manifest) -> str:
    path = list(error.absolute_path)
    last = path[-1] if path else None
    if error.validator == "anyOf" and last == "type":
        return "the type %r is not one of the types of R-20 or x_..." % (error.instance,)
    if error.validator == "anyOf" and path == ["files"]:
        return "has no rtl file and no netlist"
    if error.validator in ("pattern", "not") and (
        last in ("path", "used_by") or "include_dirs" in path
    ):
        if _is_suffix_pattern(error):
            try:
                kind = manifest["files"][path[1]]["type"]
            except (KeyError, IndexError, TypeError):
                kind = "this type"
            return "%r has a suffix that a file of the type %s does not take" % (
                error.instance,
                kind,
            )
        return "%r is not inside the design directory (a path is relative and has no .. part)" % (
            error.instance,
        )
    if "defines" in path and error.validator == "propertyNames":
        return "%r is not a name of a define (letters, digits and _, not first a digit)" % (
            error.instance,
        )
    if "defines" in path and error.validator == "pattern":
        return "%s has characters that a synthesis script may not take (letters, digits and _)" % (
            repr(error.instance),
        )
    return error.message


def _check_schema(manifest, schema) -> List[Problem]:
    problems = []
    for error in sorted(
        _validate(schema, schema, manifest, []),
        key=lambda e: [str(p) for p in e.absolute_path],
    ):
        problems.append(
            Problem(
                "error",
                _schema_rule(error, manifest),
                _where(error.absolute_path),
                _schema_message(error, manifest),
            )
        )
    return problems


# Text scans --------------------------------------------------------------------------------------


def _read_text(path: Path, limit: int = 2 * MAX_SOURCE_BYTES) -> str:
    with open(path, "rb") as handle:
        return handle.read(limit).decode("utf-8", errors="replace")


def _strip_verilog_comments(text: str) -> str:
    # One pass, so that the comment that starts first wins: the `/*` inside `//****` does not open a
    # block comment
    return re.sub(r"//[^\n]*|/\*.*?\*/", " ", text, flags=re.S)


def _strip_vhdl_comments(text: str) -> str:
    return re.sub(r"--[^\n]*", " ", text)


def _is_vhdl(path: str, entry: dict) -> bool:
    language = entry.get("language")
    if language:
        return language == "vhdl"
    return path.lower().endswith((".vhd", ".vhdl"))


def _declared(text: str, vhdl: bool) -> Set[str]:
    """The modules (or entities) that a source declares"""
    if vhdl:
        text = _strip_vhdl_comments(text)
        return set(re.findall(r"\bentity\s+([A-Za-z_]\w*)\s+is\b", text, flags=re.I))
    text = _strip_verilog_comments(text)
    return set(
        re.findall(r"\b(?:macro)?module\s+(?:(?:automatic|static)\s+)?([A-Za-z_][\w$]*)", text)
    )


_INCLUDE = re.compile(r"`include\s*(?:\"([^\"]*)\"|<([^>]*)>)")
# The name of the file is a string, or a parameter (group 2) whose default is a string (R-7, R-22)
_READMEM = re.compile(r"\$readmem[hb]\s*\(\s*(?:\"([^\"]*)\"|([A-Za-z_]\w*)\s*,)")


def _parameter_string(code: str, name: str) -> Optional[str]:
    """The string default of a parameter or localparam of a file, as a text scan sees it: the first
    `name = "..."` after a `parameter` or `localparam`. None when there is none"""
    for keyword in re.finditer(r"\b(?:parameter|localparam)\b", code):
        match = re.compile(r"\b%s\s*=\s*\"([^\"]*)\"" % re.escape(name)).search(code, keyword.end())
        if match:
            # The assignment belongs to the declaration when no ; or ) ends it first
            between = code[keyword.end() : match.start()]
            if ";" not in between and between.count(")") <= between.count("("):
                return match.group(1)
    return None


# An SPDX license expression (R-8): ids joined by AND, OR, WITH and brackets
_LICENSE_TOKEN = re.compile(
    r"\s*(\(|\)|(?:DocumentRef-[A-Za-z0-9.\-]+:)?LicenseRef-[A-Za-z0-9.\-]+|[A-Za-z0-9.\-]+\+?)"
)


def _license_ids(expression: str) -> Optional[List[str]]:
    """The ids of an SPDX license expression, or None when its syntax is wrong. The ids are not
    compared with the SPDX list: check has no copy of it"""
    tokens, position = [], 0
    while position < len(expression):
        match = _LICENSE_TOKEN.match(expression, position)
        if not match:
            if expression[position:].strip():
                return None
            break
        tokens.append(match.group(1))
        position = match.end()
    operators = {"AND", "OR", "WITH", "and", "or", "with"}
    ids: List[str] = []
    index = 0

    def term() -> bool:
        nonlocal index
        if index < len(tokens) and tokens[index] == "(":
            index += 1
            if not expr() or index >= len(tokens) or tokens[index] != ")":
                return False
            index += 1
            return True
        if index >= len(tokens) or tokens[index] in operators or tokens[index] in "()":
            return False
        ids.append(tokens[index])
        index += 1
        if index < len(tokens) and tokens[index] in ("WITH", "with"):
            index += 1
            if index >= len(tokens) or tokens[index] in operators or tokens[index] in "()":
                return False
            ids.append(tokens[index])
            index += 1
        return True

    def expr() -> bool:
        nonlocal index
        if not term():
            return False
        while index < len(tokens) and tokens[index] in ("AND", "OR", "and", "or"):
            index += 1
            if not term():
                return False
        return True

    if not tokens or not expr() or index != len(tokens):
        return None
    return ids


def _device_fields(value, where: str = ""):
    """The fields below the root of the manifest that name a device (R-14), as `where` texts"""
    if isinstance(value, dict):
        for key, item in value.items():
            here = "%s.%s" % (where, key) if where else key
            if where and key in _DEVICE_FIELDS:
                yield here
            yield from _device_fields(item, here)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from _device_fields(item, "%s[%d]" % (where, index))


def _escaping(name: str) -> bool:
    """A name that R-7 refuses: absolute, with ~, or with a .. part"""
    return (
        name.startswith(("/", "~", "\\"))
        or bool(re.match(r"^[A-Za-z]:[\\/]", name))
        or ".." in re.split(r"[\\/]", name)
        or "~" in name
    )


def _split_top(text: str, separator: str = ",") -> List[str]:
    """Split a list at a separator that is not inside brackets"""
    pieces, depth, start = [], 0, 0
    for index, char in enumerate(text):
        if char in "([{":
            depth += 1
        elif char in ")]}":
            depth -= 1
        elif char == separator and depth == 0:
            pieces.append(text[start:index])
            start = index + 1
    pieces.append(text[start:])
    return pieces


_DIRECTION = re.compile(r"\b(input|output|inout)\b")
_NOT_NAMES = {"wire", "reg", "logic", "signed", "unsigned", "var", "tri", "wand", "wor", "bit"}


def _verilog_ports(text: str, module: str) -> Optional[Dict[str, str]]:
    """The ports of a module as a text scan sees them: name to direction. None when the module is
    not found"""
    text = _strip_verilog_comments(text)
    start = re.search(
        r"\b(?:macro)?module\s+(?:(?:automatic|static)\s+)?%s\b" % re.escape(module), text
    )
    if not start:
        return None
    end = text.find("endmodule", start.end())
    body = text[start.end() : end if end >= 0 else len(text)]
    ports: Dict[str, str] = {}
    for match in _DIRECTION.finditer(body):
        position, depth = match.end(), 0
        # The declaration runs to a ;, to the ) that closes the port list, or to the next direction
        while position < len(body):
            char = body[position]
            if char in "([{":
                depth += 1
            elif char in ")]}":
                if depth == 0:
                    break
                depth -= 1
            elif char == ";" and depth == 0:
                break
            elif (
                depth == 0 and _DIRECTION.match(body, position) and not body[position - 1].isalnum()
            ):
                break
            position += 1
        for piece in _split_top(body[match.end() : position]):
            piece = re.sub(r"\[[^\]]*\]", " ", piece.split("=")[0])
            names = [w for w in re.findall(r"[A-Za-z_][\w$]*", piece) if w not in _NOT_NAMES]
            if names:
                ports[names[-1]] = match.group(1)
    return ports


def _vhdl_ports(text: str, entity: str) -> Optional[Dict[str, str]]:
    text = _strip_vhdl_comments(text)
    start = re.search(r"\bentity\s+%s\s+is\b" % re.escape(entity), text, flags=re.I)
    if not start:
        return None
    end = re.search(r"\bend\b", text[start.end() :], flags=re.I)
    body = text[start.end() : start.end() + end.start()] if end else text[start.end() :]
    ports: Dict[str, str] = {}
    for names, direction in re.findall(
        r"([\w\s,]+?)\s*:\s*(inout|in|out|buffer)\b", body, flags=re.I
    ):
        for name in names.split(","):
            words = name.split()
            if words and words[-1].lower() not in ("port", "signal"):
                direction = direction.lower()
                ports[words[-1]] = "out" if direction == "buffer" else direction
    return ports


# The check ---------------------------------------------------------------------------------------


def _walk(folder: Path):
    """The files of a design directory, as paths relative to it with /: the names that start with
    a dot (version control, editors) are not part of a design, and symlinks to directories are not
    followed"""
    for root, dirs, names in os.walk(folder):
        dirs[:] = sorted(
            d for d in dirs if not d.startswith(".") and not os.path.islink(os.path.join(root, d))
        )
        for name in sorted(names):
            if not name.startswith("."):
                path = os.path.join(root, name)
                yield os.path.relpath(path, folder).replace(os.sep, "/"), path


def _links(folder: Path):
    """The symbolic links in a design directory (files and directories, not followed), as paths
    relative to it with /; names that start with a dot are not part of a design (R-6)"""
    for root, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(dirs + names):
            path = os.path.join(root, name)
            if not name.startswith(".") and os.path.islink(path):
                yield os.path.relpath(path, folder).replace(os.sep, "/")
        dirs[:] = [d for d in dirs if not os.path.islink(os.path.join(root, d))]


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


class _Checker:
    def __init__(self, folder: Path, checksums: bool):
        self.folder = folder
        self.checksums = checksums
        self.problems: List[Problem] = []
        self.manifest: dict = {}
        self.entries: List[dict] = []

    def add(self, level: str, rule: str, where: str, message: str):
        self.problems.append(Problem(level, rule, where, message))

    def error(self, rule, where, message):
        self.add("error", rule, where, message)

    def warn(self, rule, where, message):
        self.add("warning", rule, where, message)

    # R-1, R-2 ------------------------------------------------------------------------------

    def load(self) -> bool:
        if not self.folder.is_dir():
            self.error("R-1", str(self.folder), "is not a directory (unpack an archive first)")
            return False
        file = self.folder / "design.json"
        if not file.is_file():
            self.error("R-1", "design.json", "is missing: this is not a design directory")
            return False
        try:
            manifest = json.loads(file.read_text(encoding="utf-8"))
        except (ValueError, OSError) as err:
            self.error("R-1", "design.json", "cannot be read as JSON (%s)" % err)
            return False
        if not isinstance(manifest, dict):
            self.error("R-1", "design.json", "is not a JSON object")
            return False
        self.manifest = manifest
        version = manifest.get("format_version")
        parsed = re.match(r"^(\d+)\.(\d+)$", version) if isinstance(version, str) else None
        if parsed and int(parsed.group(1)) > SUPPORTED_MAJOR:
            self.error(
                "R-2",
                "format_version",
                "%s is a higher major version than this tool reads (%d.%d): refused"
                % (version, SUPPORTED_MAJOR, SUPPORTED_MINOR),
            )
            return False
        return True

    # The schema and the fields it leaves open ----------------------------------------------

    def schema(self):
        schema = load_schema()
        self.problems += _check_schema(self.manifest, schema)
        for field in self.manifest:
            if field not in schema["properties"] and not field.startswith("x_"):
                self.warn("R-2", field, "is a field that this tool does not know: ignored")
        files = self.manifest.get("files")
        if isinstance(files, list):
            for index, entry in enumerate(files):
                if not isinstance(entry, dict):
                    continue
                self.entries.append(entry)
                for field in entry:
                    if field not in _FILE_FIELDS and not field.startswith("x_"):
                        self.warn(
                            "R-2",
                            "files[%d].%s" % (index, field),
                            "is a field that this tool does not know: ignored",
                        )
                if isinstance(entry.get("made_from"), dict):
                    self.unknown_fields(entry["made_from"], "files[%d].made_from" % index)
        for name in ("rtl", "origin", "needs"):
            self.unknown_fields(self.manifest.get(name), name)
        for name in ("ports", "hierarchy"):
            items = self.manifest.get(name)
            for index, item in enumerate(items if isinstance(items, list) else []):
                self.unknown_fields(item, "%s[%d]" % (name, index), _NESTED_FIELDS[name])
        variables = self.manifest.get("design_constraints")
        for name, item in (variables if isinstance(variables, dict) else {}).items():
            self.unknown_fields(
                item, "design_constraints.%s" % name, _NESTED_FIELDS["design_constraints"]
            )
        for where in _device_fields(self.manifest):
            # A variable or a define may have any name; only a field of the format names a device
            if not re.match(r"^(design_constraints|rtl\.defines)\.[^.\[]+$", where):
                self.error("R-14", where, "names a device, and a design is independent of it")

    def unknown_fields(self, value, where: str, known: Optional[Set[str]] = None):
        """Warn for the fields of an object inside the manifest that this format does not know (R-2)"""
        if not isinstance(value, dict):
            return
        known = known if known is not None else _NESTED_FIELDS[where.rsplit(".", 1)[-1]]
        for field in value:
            if field not in known and field not in _DEVICE_FIELDS and not field.startswith("x_"):
                self.warn(
                    "R-2",
                    "%s.%s" % (where, field),
                    "is a field that this tool does not know: ignored",
                )

    def listed(self, *types) -> List[dict]:
        return [
            e for e in self.entries if isinstance(e.get("path"), str) and e.get("type") in types
        ]

    # R-3, R-4, R-6, R-8 --------------------------------------------------------------------

    def name_and_license(self):
        name = self.manifest.get("name")
        if isinstance(name, str) and name != self.folder.resolve().name:
            self.error(
                "R-3", "name", "%r is not the name of the directory %r" % (name, self.folder.name)
            )
        licenses = [("license", self.manifest.get("license"))]
        files = self.manifest.get("files")
        for index, entry in enumerate(files if isinstance(files, list) else []):
            if isinstance(entry, dict) and "license" in entry:
                licenses.append(("files[%d].license" % index, entry["license"]))
        for where, license_ in licenses:
            if not isinstance(license_, str) or not license_:
                continue  # the schema says it
            ids = _license_ids(license_)
            if ids is None:
                self.error(
                    "R-8",
                    where,
                    "%r is not an SPDX license expression (ids joined by AND, OR, WITH and "
                    "brackets)" % license_,
                )
                continue
            if any("LicenseRef-" in i for i in ids) and not (self.folder / "LICENSE").is_file():
                self.error("R-8", where, "is %s, and the text is not in LICENSE" % license_)

    def paths(self):
        base = self.folder.resolve()
        seen: Set[str] = set()
        outside: Set[str] = set()
        for entry in self.entries:
            path = entry.get("path")
            if not isinstance(path, str):
                continue
            if path in seen:
                self.error("R-6", path, "is listed twice")
            seen.add(path)
            if re.search(r"(^|/)\.\.(/|$)", path) or path.startswith(("/", "~", "\\")):
                continue  # the schema says it
            target = self.folder / path
            real = Path(os.path.realpath(target))
            try:
                real.relative_to(base)
            except ValueError:
                self.error("R-4", path, "leads outside the design directory")
                outside.add(path)
                continue
            if not real.is_file():
                self.error("R-4", path, "does not exist")
        self.listed_paths = seen
        rtl = self.manifest.get("rtl")
        include_dirs = rtl.get("include_dirs") if isinstance(rtl, dict) else None
        for index, path in enumerate(include_dirs if isinstance(include_dirs, list) else []):
            if not isinstance(path, str) or re.search(r"(^|/)\.\.(/|$)", path):
                continue  # the schema says it
            if path.startswith(("/", "~", "\\")):
                continue
            real = Path(os.path.realpath(self.folder / path))
            where = "rtl.include_dirs[%d]" % index
            try:
                real.relative_to(base)
            except ValueError:
                self.error("R-4", where, "%r leads outside the design directory" % path)
                continue
            if not real.is_dir():
                self.error("R-4", where, "%r is not a directory of the design" % path)
        for relative in _links(self.folder):
            if relative not in outside:
                self.error("R-4", relative, "is a symbolic link, and a design directory has none")
        present = [relative for relative, _ in _walk(self.folder)]
        for relative in present:
            if relative not in seen and relative not in UNLISTED:
                self.error("R-6", relative, "is in the directory and not in files (extra_files?)")
        # Windows and macOS do not tell apart names that differ only in case
        by_case: Dict[str, str] = {}
        for relative in sorted(set(present) | seen):
            other = by_case.setdefault(relative.lower(), relative)
            if other != relative:
                self.error(
                    "R-4",
                    relative,
                    "differs only in case from %s, which Windows does not tell apart" % other,
                )

    # Text of the sources -------------------------------------------------------------------

    def source_texts(self) -> Dict[str, str]:
        """The text of the files that may read others (R-7): rtl, rtl_include, and rtl_other and
        testbench files with a Verilog or SystemVerilog suffix"""
        texts = {}
        for entry in self.listed(*_SCANNED):
            path = entry["path"]
            if entry["type"] in ("rtl_other", "testbench") and not path.lower().endswith(
                _VERILOG_SUFFIXES
            ):
                continue
            file = self.folder / path
            if file.is_file() and not re.search(r"(^|/)\.\.(/|$)", path):
                texts[path] = _read_text(file)
        return texts

    # R-5, R-40, R-42 -----------------------------------------------------------------------

    def top(self, texts):
        top = self.manifest.get("top")
        rtl = self.listed("rtl")
        netlists = self.listed("netlist")
        if rtl:
            if not isinstance(top, str):
                return
            declared: Set[str] = set()
            for entry in rtl:
                if entry["path"] in texts:
                    declared |= _declared(texts[entry["path"]], _is_vhdl(entry["path"], entry))
            if top not in declared:
                self.error("R-5", "top", "no rtl file declares a module or entity named %r" % top)
            self.hierarchy(declared)
            self.ports(rtl, texts, top)
            for entry in netlists:
                found = self.netlist_top(entry)
                if found is not None and found != top:
                    self.warn(
                        "R-5",
                        entry["path"],
                        "says the top is %r, and the manifest says %r: was it made from this RTL?"
                        % (found, top),
                    )
        elif netlists:
            found = self.netlist_top(netlists[0])
            if found is None:
                self.error(
                    "R-5", netlists[0]["path"], "has no .model or design statement for the top"
                )
            elif isinstance(top, str) and top != found:
                self.error("R-5", "top", "is %r and the netlist says %r" % (top, found))

    def testbenches(self):
        """R-19: the entries of one stage are one testbench, with one top that one of them
        declares"""
        stages: Dict[str, List[dict]] = {}
        for entry in self.listed("testbench"):
            stages.setdefault(entry.get("stage", "functional"), []).append(entry)
        for stage, entries in sorted(stages.items()):
            tops = sorted({e["top"] for e in entries if isinstance(e.get("top"), str)})
            if len(tops) > 1:
                self.error(
                    "R-19",
                    entries[0]["path"],
                    "the stage %s has the tops %s: a stage has one testbench, with one top"
                    % (stage, ", ".join(tops)),
                )
                continue
            if not tops:
                continue  # the schema says it
            declared: Set[str] = set()
            readable = False
            for entry in entries:
                file = self.folder / entry["path"]
                if not file.is_file() or re.search(r"(^|/)\.\.(/|$)", entry["path"]):
                    continue
                readable = True
                declared |= _declared(_read_text(file), _is_vhdl(entry["path"], entry))
            if readable and tops[0] not in declared:
                self.error(
                    "R-19",
                    entries[0]["path"],
                    "no testbench file of the stage %s declares a module or entity named %r"
                    % (stage, tops[0]),
                )

    def netlist_top(self, entry) -> Optional[str]:
        file = self.folder / entry["path"]
        if not file.is_file() or re.search(r"(^|/)\.\.(/|$)", entry["path"]):
            return None
        text = _read_text(file, 1 << 20)
        if entry["path"].lower().endswith(".edif"):
            match = re.search(r"\(\s*design\s+\(?\s*([^\s()]+)", text, flags=re.I)
        else:
            match = re.search(r"^\s*\.model\s+(\S+)", text, flags=re.M)
        return match.group(1) if match else None

    def hierarchy(self, declared):
        for index, item in enumerate(self.manifest.get("hierarchy") or []):
            module = item.get("module") if isinstance(item, dict) else None
            if isinstance(module, str) and module not in declared:
                self.warn("R-42", "hierarchy[%d]" % index, "%r is declared in no rtl file" % module)

    def ports(self, rtl, texts, top):
        ports = self.manifest.get("ports")
        if not isinstance(ports, list):
            return
        found = None
        for entry in rtl:
            text = texts.get(entry["path"])
            if text is None:
                continue
            vhdl = _is_vhdl(entry["path"], entry)
            found = _vhdl_ports(text, top) if vhdl else _verilog_ports(text, top)
            if found is not None:
                break
        if found is None:
            return
        for index, port in enumerate(ports):
            if not isinstance(port, dict) or not isinstance(port.get("name"), str):
                continue
            name = port["name"]
            if name not in found:
                self.warn("R-40", "ports[%d]" % index, "%r is not declared by %r" % (name, top))
            elif port.get("direction") in ("in", "out", "inout"):
                wanted = {"in": "input", "out": "output", "inout": "inout"}[port["direction"]]
                have = found[name]
                have = {"in": "input", "out": "output"}.get(have, have)
                if have != wanted:
                    self.warn(
                        "R-40",
                        "ports[%d]" % index,
                        "%r is %s in the manifest and %s in %r"
                        % (name, port["direction"], have, top),
                    )

    # R-7, R-21, R-22 -----------------------------------------------------------------------

    def reads(self, texts):
        """R-7: the reads of a source stay inside and an `include names a listed header. R-21 and
        R-22, for the rtl and rtl_include files: each $readmem names one mem_init file"""
        mem_init = {e["path"]: e for e in self.listed("mem_init")}
        includable = {e["path"] for e in self.listed(*_INCLUDABLE)}
        types = {e["path"]: e.get("type") for e in self.entries if isinstance(e.get("path"), str)}
        rtl = self.manifest.get("rtl")
        include_dirs = rtl.get("include_dirs") if isinstance(rtl, dict) else None
        include_dirs = [d for d in (include_dirs or []) if isinstance(d, str)]
        kinds = {e["path"]: e for e in self.listed(*_SCANNED)}
        readers: Dict[str, Set[str]] = {}
        unresolved: Set[str] = set()  # the files with a $readmem that the scan cannot follow
        for path, text in sorted(texts.items()):
            entry = kinds.get(path, {})
            if _is_vhdl(path, entry):
                continue  # the scan reads Verilog and SystemVerilog only
            code = _strip_verilog_comments(text)
            for match in _INCLUDE.finditer(code):
                name = match.group(1) if match.group(1) is not None else match.group(2)
                if _escaping(name):
                    self.error("R-7", path, "`include %r leaves the design directory" % name)
                    continue
                self.include(path, name, include_dirs, includable, types)
            memory = entry.get("type") in _RTL_LIKE
            for match in _READMEM.finditer(code):
                name = match.group(1)
                if name is None:
                    name = _parameter_string(code, match.group(2))
                    if name is None:
                        unresolved.add(path)
                        if memory:
                            self.warn(
                                "R-22",
                                path,
                                "$readmem reads the file named by %s, which has no string default "
                                "in this file: check cannot see which file it is" % match.group(2),
                            )
                        continue
                if _escaping(name):
                    self.error("R-7", path, "$readmem %r leaves the design directory" % name)
                    continue
                if memory:
                    hit = self.mem_init_of(path, name, mem_init)
                    if hit:
                        readers.setdefault(hit, set()).add(path)
        rtl_files = {e["path"] for e in self.listed("rtl")}
        for path, entry in sorted(mem_init.items()):
            used_by = entry.get("used_by")
            if path not in readers and used_by not in unresolved:
                self.warn("R-22", path, "is a mem_init file that no rtl file reads")
            if entry.get("format") == "mif" or path.lower().endswith(".mif"):
                self.warn(
                    "R-22",
                    path,
                    "has the format mif: $readmemh and $readmemb read text in hex or binary, and "
                    "the design needs a conversion before it synthesizes with it",
                )
            suffix = os.path.splitext(path)[1].lower()
            if suffix in _MEM_SUFFIXES and entry.get("format") not in (None, _MEM_SUFFIXES[suffix]):
                self.warn(
                    "R-21",
                    path,
                    "has the format %s and the suffix %s" % (entry.get("format"), suffix),
                )
            if isinstance(used_by, str) and used_by not in rtl_files:
                self.warn("R-21", path, "used_by %r is not an rtl file of the design" % used_by)
            elif isinstance(used_by, str):
                rtl_readers = sorted(readers.get(path, set()) & rtl_files)
                if rtl_readers and used_by not in rtl_readers:
                    self.warn(
                        "R-21",
                        path,
                        "used_by is %r, and the file is read by %s"
                        % (used_by, ", ".join(rtl_readers)),
                    )

    def include(self, path, name, include_dirs, includable, types):
        """R-7: an `include names a listed rtl_include or rtl_other file, relative to the file
        that includes it or to one of rtl.include_dirs"""
        clean = name.replace("\\", "/")
        folder = path.rsplit("/", 1)[0] if "/" in path else ""
        candidates = []
        for base in [folder] + include_dirs:
            joined = os.path.normpath(os.path.join(base, clean)).replace(os.sep, "/")
            candidates.append(joined)
        for candidate in candidates:
            if candidate in includable:
                return
        for candidate in candidates:
            if candidate in types:
                self.error(
                    "R-7",
                    path,
                    "`include %r names %s, which is listed as %s and not as rtl_include or "
                    "rtl_other" % (name, candidate, types[candidate]),
                )
                return
        self.error(
            "R-7",
            path,
            "`include %r names no rtl_include or rtl_other file, next to the file or in "
            "rtl.include_dirs" % name,
        )

    def mem_init_of(self, path, name, mem_init) -> Optional[str]:
        """R-22: the mem_init file that a $readmem of an rtl file names, by its base name. A
        directory part chooses between files of the same base name"""
        clean = name.replace("\\", "/")
        while clean.startswith("./"):
            clean = clean[2:]
        base = clean.rsplit("/", 1)[-1]
        hits = sorted(p for p in mem_init if p.rsplit("/", 1)[-1] == base)
        if not hits:
            self.error("R-22", path, "$readmem %r has no mem_init file named %s" % (name, base))
            return None
        exact = [p for p in hits if p == clean or p.endswith("/" + clean)]
        if len(exact) == 1:
            return exact[0]
        if len(hits) > 1:
            self.error(
                "R-22",
                path,
                "$readmem %r could be any of %s: give the directory part that tells them apart"
                % (name, ", ".join(hits)),
            )
            return None
        if "/" in clean:
            self.warn(
                "R-22",
                path,
                "$readmem %r differs from the path %s in the directory part" % (name, hits[0]),
            )
        return hits[0]

    # R-13 ----------------------------------------------------------------------------------

    def variables(self):
        declared = self.manifest.get("design_constraints")
        declared = declared if isinstance(declared, dict) else {}
        used: Set[str] = set()
        for entry in self.listed("sdc"):
            file = self.folder / entry["path"]
            if not file.is_file() or re.search(r"(^|/)\.\.(/|$)", entry["path"]):
                continue
            text = re.sub(r"(?m)^\s*#.*$", "", _read_text(file))
            text = text.replace("\\$", "")  # \$ is a $ that is not a variable
            for _ in re.finditer(r"\$\{[^}]*\}", text):
                self.error("R-13", entry["path"], "has a ${name}: only $name is supported")
                break
            for name in re.findall(r"\$([A-Za-z_][A-Za-z0-9_]*)", re.sub(r"\$\{[^}]*\}", "", text)):
                used.add(name)
                if name not in declared:
                    self.error(
                        "R-13",
                        entry["path"],
                        "uses $%s, which design_constraints does not declare" % name,
                    )
        for name in declared:
            if name not in used:
                self.warn(
                    "R-13", "design_constraints.%s" % name, "is used by no sdc file"
                )

    # R-25, R-26, R-43 ------------------------------------------------------------------------

    def labels(self):
        seen: Set[str] = set()
        netlists = self.listed("netlist")
        for entry in netlists:
            label = entry.get("label")
            if label is None and len(netlists) > 1:
                self.error("R-25", entry["path"], "needs a label: the design has several netlists")
            if isinstance(label, str):
                if label in seen:
                    self.error(
                        "R-25", entry["path"], "has the label %r, which another netlist has" % label
                    )
                seen.add(label)

    def limits(self):
        rtl = self.listed("rtl")
        if len(rtl) > MAX_RTL_FILES:
            self.error("R-26", "files", "has %d rtl files, at most %d" % (len(rtl), MAX_RTL_FILES))
        for entry in self.listed("rtl", "rtl_include", "rtl_other"):
            file = self.folder / entry["path"]
            if file.is_file() and file.stat().st_size > MAX_SOURCE_BYTES:
                self.error("R-26", entry["path"], "is over %d bytes" % MAX_SOURCE_BYTES)
        total = 0
        for _, path in _walk(self.folder):
            try:
                total += os.lstat(path).st_size
            except OSError:
                pass
        if total > MAX_DIRECTORY_BYTES:
            self.error(
                "R-26", "", "the directory is %d bytes, at most %d" % (total, MAX_DIRECTORY_BYTES)
            )
        for entry in self.listed("context"):
            file = self.folder / entry["path"]
            if file.is_file() and file.stat().st_size > MAX_CONTEXT_BYTES:
                self.error("R-43", entry["path"], "is over %d bytes" % MAX_CONTEXT_BYTES)

    # R-27 ----------------------------------------------------------------------------------

    def checksum_file(self):
        file = self.folder / CHECKSUMS
        if not file.is_file():
            if self.checksums:
                self.error(
                    "R-27",
                    CHECKSUMS,
                    "is missing (use --no-checksums while the design is in development)",
                )
            return
        listed: Dict[str, str] = {}
        for number, line in enumerate(_read_text(file, 64 << 20).splitlines(), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            match = re.match(r"^([0-9a-f]{64})\s[ *](.+)$", line)
            if not match:
                self.error("R-27", CHECKSUMS, "line %d is not '<sha256>  <path>'" % number)
                continue
            listed[match.group(2)] = match.group(1)
        present = {relative for relative, _ in _walk(self.folder) if relative != CHECKSUMS}
        for path in sorted(present - set(listed)):
            self.error("R-27", path, "is in the directory and not in %s" % CHECKSUMS)
        for path in sorted(set(listed) - present):
            self.error("R-27", path, "is in %s and missing from the directory" % CHECKSUMS)
        for path in sorted(present & set(listed)):
            if _sha256(self.folder / path) != listed[path]:
                self.error("R-27", path, "differs from its checksum")


def check(directory, checksums: bool = True) -> List[Problem]:
    """Check a design directory and return its problems, errors and warnings, in the order of the
    rules. checksums=False does not need CHECKSUMS.sha256 (a design in development), but a file
    that exists is still checked"""
    folder = Path(os.fspath(directory))
    checker = _Checker(folder, checksums)
    if checker.load():
        checker.schema()
        checker.name_and_license()
        checker.paths()
        texts = checker.source_texts()
        checker.top(texts)
        checker.testbenches()
        checker.reads(texts)
        checker.variables()
        checker.labels()
        checker.limits()
        checker.checksum_file()
    order = {"error": 0, "warning": 1}
    return sorted(checker.problems, key=lambda p: (_rule_key(p.rule), order[p.level]))


def _rule_key(rule: str):
    match = re.match(r"R-(\d+)(\w*)", rule)
    return (int(match.group(1)), match.group(2)) if match else (0, rule)


def main(argv=None) -> int:
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        description="Check a design directory: one line per problem, exit 1 when there is an error."
    )
    parser.add_argument("directory", nargs="+", help="a design directory (it has a design.json)")
    parser.add_argument(
        "--no-checksums",
        action="store_true",
        help="do not require CHECKSUMS.sha256 (a design in development)",
    )
    arguments = parser.parse_args(argv)
    failed = False
    for directory in arguments.directory:
        problems = check(directory, checksums=not arguments.no_checksums)
        for problem in problems:
            prefix = "%s: " % directory if len(arguments.directory) > 1 else ""
            print(prefix + str(problem), file=sys.stderr)
        failed = failed or bool(errors_of(problems))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
