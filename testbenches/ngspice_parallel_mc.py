#!/usr/bin/env python3
"""
Parallel ngspice PVT & Monte Carlo Simulation Runner.

Supports netlist directives:
  **nr_workers   = 8
  **nr_mc_sims   = 100
  **max_failures = 50
  **pvt_process  = mos_tt_mismatch, mos_ff_mismatch
  **pvt_temp     = -40, 27, 125
  **pvt_vdd      = 1.08, 1.2, 1.32
  **pvt_param cl = 0.1p, 0.5p
  **results_plot_begin
  **dc_gain [dB], <40
  **results_plot_end

Quick examples:
  python ngspice_pvt_mc.py simulations/tb.spice
  python ngspice_pvt_mc.py simulations/tb.spice -n 20 -w 8 --seed 42
  python ngspice_pvt_mc.py simulations/tb.spice --dry-run
  python ngspice_pvt_mc.py simulations/tb.spice -s
  python ngspice_pvt_mc.py simulations/tb.spice --no-plot
"""

from __future__ import annotations

import argparse
import csv
import itertools
import math
import operator
import os
import random
import re
import subprocess
import sys
import time
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
from multiprocessing import Pool
from pathlib import Path

import numpy as np

# ---------------------------------------------------------------------------
# Constants & Patterns
# ---------------------------------------------------------------------------
RESULTS_BEGIN_TAG = "results_save_begin"
RESULTS_END_TAG = "results_save_end"
PLOT_BEGIN_TAG = "**results_plot_begin"
PLOT_END_TAG = "**results_plot_end"

STATUS_SUFFIX = "status"
PASS_STR = "PASSED"
FAIL_STR = "FAILED"
ROW_STATUS_COL = f"row_{STATUS_SUFFIX}"
FAILURE_REASON_COL = f"failure_reason_{STATUS_SUFFIX}"

DEFAULT_WORKERS = 10
DEFAULT_MC_SIMS = 100
DEFAULT_MAX_FAILURES = 50

LIB_LINE_RE = re.compile(
    r'^([ \t]*\.lib[ \t]+(?:"[^"]+"|\'[^\']+\'|\S+)[ \t]+)([^\s;*]+)(.*)$',
    re.MULTILINE | re.IGNORECASE,
)

SI_PREFIXES = {
    -18: "a", -15: "f", -12: "p", -9: "n", -6: "µ", -3: "m",
    0: "", 3: "k", 6: "M", 9: "G", 12: "T", 15: "P",
}

SI_MULTIPLIERS = {
    "a": 1e-18, "f": 1e-15, "p": 1e-12, "n": 1e-9,
    "u": 1e-6, "µ": 1e-6, "m": 1e-3,
    "k": 1e3, "K": 1e3,
    "meg": 1e6, "MEG": 1e6, "M": 1e6,
    "g": 1e9, "G": 1e9, "t": 1e12, "T": 1e12,
}

FILTER_OPS = {
    "<=": operator.le,
    ">=": operator.ge,
    "!=": operator.ne,
    "==": operator.eq,
    "<": operator.lt,
    ">": operator.gt,
}


# ---------------------------------------------------------------------------
# Data Models
# ---------------------------------------------------------------------------
@dataclass
class PlotSpec:
    name: str
    unit: str = ""
    rules: list[tuple[str, float]] = field(default_factory=list)


@dataclass
class PvtCorner:
    label: str
    safe_id: str
    process: list[str] | None
    process_disp: str
    temp: str | None
    temp_disp: str
    vdd: str | None
    vdd_disp: str
    extra_params: dict[str, str] = field(default_factory=dict)


@dataclass
class WorkerTask:
    task_id: int
    target_runs: int
    base_seed: int
    base_netlist: str
    netlist_name: str
    sim_dir: Path
    run_results_dir: Path
    corner: PvtCorner
    filter_rules: dict[str, list[tuple[str, float]]]
    max_failures: int
    retry_spec_fails: bool = False


@dataclass
class WorkerResult:
    corner_label: str
    part_file: Path
    warnings: list[str]
    skipped: int
    skip_reasons: dict[str, int]
    valid_count: int
    target_runs: int


# ---------------------------------------------------------------------------
# SI Formatting & Parsing Helpers
# ---------------------------------------------------------------------------
def is_status_col(col_name: str) -> bool:
    return col_name.endswith(f"_{STATUS_SUFFIX}")


def get_si_scale(val: float) -> tuple[float, str, int]:
    abs_val = abs(val)
    if abs_val == 0 or not math.isfinite(abs_val):
        return 1.0, "", 0
    exp = int(math.floor(math.log10(abs_val) / 3.0) * 3)
    exp = max(min(SI_PREFIXES), min(max(SI_PREFIXES), exp))
    return 10.0 ** exp, SI_PREFIXES[exp], exp


def format_si(val: float, unit: str = "") -> str:
    if not math.isfinite(val):
        return str(val)
    if val == 0:
        return f"0 {unit}".strip()

    scale, prefix, exp = get_si_scale(val)
    scaled = val / scale
    abs_scaled = abs(scaled)
    decimals = 1 if abs_scaled >= 100 else (2 if abs_scaled >= 10 else 3)

    if round(abs_scaled, decimals) >= 1000 and (exp + 3) in SI_PREFIXES:
        exp += 3
        scale = 10.0 ** exp
        prefix = SI_PREFIXES[exp]
        scaled = val / scale
        decimals = 3

    num_str = f"{scaled:.{decimals}f}".rstrip("0").rstrip(".")
    if num_str == "-0":
        num_str = "0"
    suffix = f"{prefix}{unit}"
    return f"{num_str} {suffix}" if suffix else num_str


def parse_spice_float(val_str: str) -> float:
    s = val_str.strip()
    m = re.match(r"^([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*([a-zA-Zµ]*)$", s)
    if not m:
        raise ValueError(f"Invalid numeric threshold: {val_str!r}")
    num = float(m.group(1))
    suffix = m.group(2)
    if not suffix:
        return num
    if suffix in SI_MULTIPLIERS:
        return num * SI_MULTIPLIERS[suffix]
    if suffix.lower() in SI_MULTIPLIERS:
        return num * SI_MULTIPLIERS[suffix.lower()]
    raise ValueError(f"Unknown SI suffix {suffix!r} in threshold {val_str!r}")


def parse_csv_tokens(raw_str: str) -> list[str]:
    return [tok.strip() for tok in raw_str.split(",") if tok.strip()]


def _to_float_or_nan(val) -> float:
    try:
        return float(val)
    except (ValueError, TypeError):
        return float("nan")


# ---------------------------------------------------------------------------
# Netlist Directive Parsing
# ---------------------------------------------------------------------------
def parse_int_directive(netlist_text: str, name: str, default: int) -> tuple[int, bool]:
    m = re.search(rf"^[ \t]*\*\*{re.escape(name)}[ \t]*=[ \t]*(\d+)[ \t]*$", netlist_text, re.MULTILINE)
    return (int(m.group(1)), True) if m else (default, False)


def parse_str_directive(netlist_text: str, name: str) -> str | None:
    m = re.search(rf"^[ \t]*\*\*{re.escape(name)}[ \t]*=[ \t]*(\S.+?)[ \t]*$", netlist_text, re.MULTILINE | re.IGNORECASE)
    if not m:
        return None
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "_", m.group(1).strip()).strip("_")
    return cleaned or None


def resolve_run_prefix(netlist_name: str, sim_name: str | None, n_corners: int, nr_mc_sims: int) -> str:
    if sim_name:
        return sim_name
    if n_corners > 1 and nr_mc_sims > 1:
        return f"{netlist_name}_pvt_mc_{n_corners}x{nr_mc_sims}"
    if n_corners > 1:
        return f"{netlist_name}_pvt_{n_corners}corners"
    if nr_mc_sims > 1:
        return f"{netlist_name}_mc_{nr_mc_sims}runs"
    return netlist_name


def parse_plot_line(line: str) -> PlotSpec | None:
    entry = re.sub(r"^\s*\*\*", "", line).strip()
    if not entry:
        return None

    unit = ""
    trailing_unit = re.search(r"\s+\[([^\]]+)\]\s*$", entry)
    if trailing_unit:
        unit = trailing_unit.group(1).strip()
        entry = entry[:trailing_unit.start()].strip()

    parts = [p.strip() for p in entry.split(",") if p.strip()]
    if not parts:
        return None

    var_name = parts[0]
    if not unit:
        m_space = re.match(r"^(.*?)\s+\[([^\]]+)\]\s*$", var_name)
        if m_space:
            var_name, unit = m_space.group(1).strip(), m_space.group(2).strip()
        elif not var_name.startswith("@"):
            m_tight = re.match(r"^([^\[\]]+)\[([^\]]+)\]$", var_name)
            if m_tight:
                var_name, unit = m_tight.group(1).strip(), m_tight.group(2).strip()

    rules: list[tuple[str, float]] = []
    for cond in parts[1:]:
        m = re.match(r"^(<=|>=|!=|==|<|>)\s*(.+)$", cond)
        if not m:
            raise ValueError(f"Invalid filter condition {cond!r} on line {line!r}")
        rules.append((m.group(1), parse_spice_float(m.group(2))))

    return PlotSpec(name=var_name, unit=unit, rules=rules)


def parse_plot_config(netlist_text: str) -> tuple[list[PlotSpec], dict[str, list[tuple[str, float]]]]:
    pattern = re.compile(rf"{re.escape(PLOT_BEGIN_TAG)}(.*?){re.escape(PLOT_END_TAG)}", re.DOTALL)
    match = pattern.search(netlist_text)
    specs: list[PlotSpec] = []
    filter_rules: dict[str, list[tuple[str, float]]] = {}
    if match:
        for line in match.group(1).strip().splitlines():
            spec = parse_plot_line(line)
            if not spec:
                continue
            specs.append(spec)
            if spec.rules:
                filter_rules.setdefault(spec.name, []).extend(spec.rules)
    return specs, filter_rules


def detect_default_process(netlist_text: str) -> str:
    m = LIB_LINE_RE.search(netlist_text)
    return m.group(2).strip() if m else "nominal"


def detect_default_temp(netlist_text: str) -> str:
    m = re.search(r"^[ \t]*\.temp[ \t]+(\S+)", netlist_text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip()
    m = re.search(r"^[ \t]*\.options?\b[^\r\n]*\btemp\s*=\s*(\S+)", netlist_text, re.MULTILINE | re.IGNORECASE)
    return m.group(1).strip() if m else "27"


def detect_default_vdd(netlist_text: str) -> str:
    for pm in re.finditer(
        r"^[ \t]*\.param\b[^\r\n]*(?:\r?\n[ \t]*\+[^\r\n]*)*",
        netlist_text,
        re.MULTILINE | re.IGNORECASE,
    ):
        vm = re.search(r"\bvdd\s*=\s*(\{[^}]*\}|\S+)", pm.group(0), re.IGNORECASE)
        if vm:
            return vm.group(1).strip()
    sm = re.search(
        r"^[ \t]*vdd[ \t]+\S+[ \t]+\S+[ \t]+(?:dc[ \t]+)?(\{[^}]*\}|\S+)",
        netlist_text,
        re.MULTILINE | re.IGNORECASE,
    )
    return sm.group(1).strip() if sm else "nominal"


def parse_pvt_config(netlist_text: str) -> tuple[list[PvtCorner], list[str], bool]:
    pvt_enabled = False

    process_groups: list[list[str]] = []
    for m in re.finditer(r"^[ \t]*\*\*pvt_process[ \t]*=[ \t]*(.+)$", netlist_text, re.MULTILINE | re.IGNORECASE):
        tokens = parse_csv_tokens(m.group(1))
        if tokens:
            process_groups.append(tokens)
            pvt_enabled = True
    process_product = list(itertools.product(*process_groups)) if process_groups else [None]

    m_temp = re.search(r"^[ \t]*\*\*pvt_temp[ \t]*=[ \t]*(.+)$", netlist_text, re.MULTILINE | re.IGNORECASE)
    temps = parse_csv_tokens(m_temp.group(1)) if m_temp else [None]
    pvt_enabled = pvt_enabled or bool(m_temp)

    m_vdd = re.search(r"^[ \t]*\*\*pvt_vdd[ \t]*=[ \t]*(.+)$", netlist_text, re.MULTILINE | re.IGNORECASE)
    vdds = parse_csv_tokens(m_vdd.group(1)) if m_vdd else [None]
    pvt_enabled = pvt_enabled or bool(m_vdd)

    extra_params: dict[str, list[str]] = {}
    for mp in re.finditer(
        r"^[ \t]*\*\*pvt_param[ \t]+([A-Za-z_][A-Za-z0-9_]*)[ \t]*=[ \t]*(.+)$",
        netlist_text,
        re.MULTILINE | re.IGNORECASE,
    ):
        pvals = parse_csv_tokens(mp.group(2))
        if pvals:
            extra_params[mp.group(1).strip()] = pvals
            pvt_enabled = True

    default_proc = detect_default_process(netlist_text)
    default_temp = detect_default_temp(netlist_text)
    default_vdd = detect_default_vdd(netlist_text)

    extra_names = list(extra_params.keys())
    extra_product = list(itertools.product(*(extra_params[k] for k in extra_names))) if extra_names else [()]

    corners: list[PvtCorner] = []
    for proc_tuple, temp, vdd, extras in itertools.product(process_product, temps, vdds, extra_product):
        extra_dict = dict(zip(extra_names, extras))
        proc_list = list(proc_tuple) if proc_tuple is not None else None
        proc_disp = "+".join(proc_list) if proc_list is not None else default_proc
        temp_disp = temp if temp is not None else default_temp
        vdd_disp = vdd if vdd is not None else default_vdd

        label_parts = [proc_disp, f"{temp_disp}C"]
        if vdd is not None or default_vdd != "nominal":
            label_parts.append(str(vdd_disp) if str(vdd_disp).lower().endswith("v") else f"{vdd_disp}V")
        label_parts.extend(f"{k}={v}" for k, v in extra_dict.items())

        label = "_".join(label_parts)
        safe_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", label)
        corners.append(
            PvtCorner(
                label=label,
                safe_id=safe_id,
                process=proc_list,
                process_disp=proc_disp,
                temp=temp,
                temp_disp=temp_disp,
                vdd=vdd,
                vdd_disp=vdd_disp,
                extra_params=extra_dict,
            )
        )

    return corners, extra_names, pvt_enabled


# ---------------------------------------------------------------------------
# Netlist Patching (Process, Temp, VDD, Params, Control Loop)
# ---------------------------------------------------------------------------
def corners_share_prefix(target: str, existing: str) -> bool:
    t, e = target.strip().lower(), existing.strip().lower()
    if not t or not e:
        return False
    if t == e:
        return True
    t_parts = re.split(r"[_-]", t, maxsplit=1)
    e_parts = re.split(r"[_-]", e, maxsplit=1)
    if len(t_parts) > 1 or len(e_parts) > 1:
        return bool(t_parts[0]) and t_parts[0] == e_parts[0]
    return len(os.path.commonprefix([t, e])) >= 3


def patch_process_corners(netlist_text: str, corners: list[str] | None) -> tuple[str, list[str]]:
    if not corners:
        return netlist_text, []
    matches = list(LIB_LINE_RE.finditer(netlist_text))
    if not matches:
        return netlist_text, [f"No .lib line found to apply process corner(s) {', '.join(corners)}"]

    orig_corners = [m.group(2) for m in matches]
    replacements: dict[int, str] = {}
    warnings: list[str] = []

    for corner in corners:
        if len(matches) == 1:
            targets = [0]
        else:
            targets = [i for i, orig in enumerate(orig_corners) if corners_share_prefix(corner, orig)]
            if not targets:
                targets = [0]
                if 0 in replacements:
                    warnings.append(
                        f"Process corner '{corner}' matched no .lib prefix; "
                        f"falling back to first .lib (overwriting '{replacements[0]}')"
                    )
        for idx in targets:
            replacements[idx] = corner

    parts: list[str] = []
    last_end = 0
    for idx, m in enumerate(matches):
        parts.append(netlist_text[last_end:m.start()])
        parts.append(f"{m.group(1)}{replacements[idx]}{m.group(3)}" if idx in replacements else m.group(0))
        last_end = m.end()
    parts.append(netlist_text[last_end:])
    return "".join(parts), warnings


def patch_temperature(netlist_text: str, temp_str: str) -> str:
    patched = re.sub(r"^[ \t]*\.temp\b[^\r\n]*\r?\n?", "", netlist_text, flags=re.MULTILINE | re.IGNORECASE)
    patched = re.sub(
        r"^[ \t]*\.options?\b[^\r\n]*$",
        lambda m: re.sub(r"\btemp\s*=\s*\S+", "", m.group(0), flags=re.IGNORECASE),
        patched,
        flags=re.MULTILINE | re.IGNORECASE,
    )
    for anchor in (r"^[ \t]*\.control\b", r"^[ \t]*\.end\b"):
        m = re.search(anchor, patched, re.MULTILINE | re.IGNORECASE)
        if m:
            return patched[:m.start()] + f".temp {temp_str}\n" + patched[m.start():]
    return patched + f"\n.temp {temp_str}\n"


def patch_param_or_source(netlist_text: str, name: str, val_str: str, allow_add_param: bool = True) -> tuple[str, str]:
    found = False

    def _replace_param(m: re.Match) -> str:
        nonlocal found
        new_block, cnt = re.subn(
            rf"(\b{re.escape(name)}\s*=\s*)(\{{[^}}]*\}}|\S+)",
            lambda mm: mm.group(1) + val_str,
            m.group(0),
            flags=re.IGNORECASE,
        )
        if cnt:
            found = True
        return new_block

    patched = re.sub(
        r"^[ \t]*\.param\b[^\r\n]*(?:\r?\n[ \t]*\+[^\r\n]*)*",
        _replace_param,
        netlist_text,
        flags=re.MULTILINE | re.IGNORECASE,
    )
    if found:
        return patched, "param"

    src_m = re.search(
        rf"^([ \t]*{re.escape(name)}[ \t]+\S+[ \t]+\S+[ \t]+)(.*)$",
        netlist_text,
        re.MULTILINE | re.IGNORECASE,
    )
    if src_m and name[0].lower() in ("v", "i"):
        prefix, rest = src_m.group(1), src_m.group(2)
        dc_m = re.search(r"(\bdc[ \t]+)(\{[^}]*\}|\S+)", rest, re.IGNORECASE)
        if dc_m:
            new_rest = rest[:dc_m.start(2)] + val_str + rest[dc_m.end(2):]
        else:
            first_m = re.match(r"^(\{[^}]*\}|\S+)(.*)$", rest.strip())
            if first_m and first_m.group(1).lower() not in ("ac", "pulse", "sin", "pwl", "exp", "sffm"):
                new_rest = val_str + first_m.group(2)
            else:
                new_rest = f"dc {val_str} {rest}"
        return netlist_text[:src_m.start()] + prefix + new_rest + netlist_text[src_m.end():], "source"

    if allow_add_param:
        ctrl_m = re.search(r"^[ \t]*\.control\b", netlist_text, re.MULTILINE | re.IGNORECASE)
        pos = ctrl_m.start() if ctrl_m else len(netlist_text)
        return netlist_text[:pos] + f".param {name}={val_str}\n" + netlist_text[pos:], "added_param"

    return netlist_text, "not_found"


def apply_pvt_to_netlist(base_netlist: str, corner: PvtCorner) -> tuple[str, list[str]]:
    patched = base_netlist
    warnings: list[str] = []

    if corner.process is not None:
        patched, proc_warn = patch_process_corners(patched, corner.process)
        warnings.extend(proc_warn)

    if corner.temp is not None:
        patched = patch_temperature(patched, corner.temp)

    if corner.vdd is not None:
        patched, mode = patch_param_or_source(patched, "vdd", corner.vdd, allow_add_param=False)
        if mode == "not_found":
            warnings.append(
                f"Could not find '.param vdd=...' or 'VDD <n+> <n-> <val>' source for pvt_vdd={corner.vdd}"
            )

    for pname, pval in corner.extra_params.items():
        patched, _ = patch_param_or_source(patched, pname, pval, allow_add_param=True)

    return patched, warnings


def build_worker_netlist(base_netlist: str, num_runs: int, seed: int) -> tuple[str, str]:
    ctrl_re = re.compile(
        rf"(\.control\b)((?:(?!\.endc\b).)*?{re.escape(RESULTS_BEGIN_TAG)}.*?)(\.endc\b)",
        re.IGNORECASE | re.DOTALL,
    )
    match = ctrl_re.search(base_netlist)
    if not match:
        raise ValueError(
            f"No '.control ... .endc' block containing '{RESULTS_BEGIN_TAG}' found in the netlist."
        )

    body = re.sub(
        r"^[ \t]*(?:quit|exit)(?:[ \t]+\d+)?[ \t]*\r?\n?",
        "",
        match.group(2),
        flags=re.MULTILINE | re.IGNORECASE,
    ).strip()

    looped_control = (
        f"{match.group(1)}\n"
        f"set num_threads=1\n"
        f"setseed {seed}\n"
        f"repeat {num_runs}\n"
        f"    reset\n"
        f"{body}\n"
        f"    destroy all\n"
        f"end\n"
        f"quit\n"
        f"{match.group(3)}"
    )
    return base_netlist[:match.start()] + looped_control + base_netlist[match.end():], looped_control


# ---------------------------------------------------------------------------
# Spec Evaluation & Worker Execution
# ---------------------------------------------------------------------------
def is_valid_param_name(name: str) -> bool:
    if not name:
        return False
    outside = re.sub(r"\([^)]*\)|\[[^\]]*\]", "", name)
    return not re.search(r"\s", outside)


def evaluate_spec_rules(
    result: dict,
    filter_rules: dict[str, list[tuple[str, float]]],
) -> tuple[str | None, str | None]:
    """
    Evaluate all filter_rules on a parsed simulation result dict.
    Populates `<metric>_status`, `row_status`, and `failure_reason_status`.

    Returns:
      (hard_skip_reason, spec_fail_reason)
      - hard_skip_reason is set if a required metric is missing or non-finite (should retry).
      - spec_fail_reason is set if one or more spec thresholds failed.
    """
    if not filter_rules:
        return None, None

    lower_map = {k.lower(): v for k, v in result.items()}
    failures: list[str] = []

    for var_name, rules in filter_rules.items():
        if is_status_col(var_name):
            continue
        if var_name in result:
            val = result[var_name]
        elif var_name.lower() in lower_map:
            val = lower_map[var_name.lower()]
        else:
            return f"{var_name}_missing", None

        if val is None or not math.isfinite(val):
            return f"{var_name}_non_finite", None

        col = f"{var_name}_{STATUS_SUFFIX}"
        result[col] = PASS_STR
        for op_str, thresh in rules:
            if FILTER_OPS[op_str](val, thresh):
                result[col] = FAIL_STR
                failures.append(f"{var_name} = {val:g} {op_str} {thresh:g}")
                break

    if failures:
        reason = " | ".join(failures)
        result[ROW_STATUS_COL] = FAIL_STR
        result[FAILURE_REASON_COL] = reason
        return None, reason

    result[ROW_STATUS_COL] = PASS_STR
    result[FAILURE_REASON_COL] = ""
    return None, None


def chunk_counts(total: int, n_chunks: int) -> list[int]:
    n_chunks = max(1, min(total, n_chunks))
    base, rem = divmod(total, n_chunks)
    return [base + (1 if i < rem else 0) for i in range(n_chunks)]


def run_worker(task: WorkerTask) -> WorkerResult:
    rng = random.Random(task.base_seed + task.task_id * 1_000_003)
    corner = task.corner
    tag = f"{task.netlist_name}_{corner.safe_id}_task_{task.task_id}"

    worker_spice = task.sim_dir / f"{tag}.spice"
    part_csv = task.run_results_dir / f"{tag}_results.csv"
    debug_log = task.run_results_dir / f"{tag}_ngspice_error.log"

    env = os.environ.copy()
    env.setdefault("OMP_NUM_THREADS", "1")
    if (task.sim_dir / ".spiceinit").is_file():
        env["SPICE_USERINIT_DIR"] = str(task.sim_dir)

    block_re = re.compile(
        rf"^[ \t]*{re.escape(RESULTS_BEGIN_TAG)}[ \t]*\r?\n(.*?)^[ \t]*{re.escape(RESULTS_END_TAG)}[ \t]*$",
        re.DOTALL | re.MULTILINE,
    )

    pvt_netlist, pvt_warnings = apply_pvt_to_netlist(task.base_netlist, corner)
    warnings = [f"Task {task.task_id} ({corner.label}) | Warning: {w}" for w in pvt_warnings]

    valid_rows: list[dict] = []
    fieldnames: list[str] = []
    fail_count = 0
    skip_reasons: Counter = Counter()
    has_error = bool(pvt_warnings)
    last_output = ""
    last_control = ""
    last_seed = 0
    batch_nr = 0
    prev_rejected_sig = None

    try:
        while len(valid_rows) < task.target_runs and fail_count < task.max_failures:
            needed = task.target_runs - len(valid_rows)
            batch_nr += 1
            last_seed = rng.randint(1, 2_147_483_646)

            worker_text, last_control = build_worker_netlist(pvt_netlist, needed, last_seed)
            worker_spice.write_text(worker_text, encoding="utf-8")

            try:
                last_output = subprocess.check_output(
                    ["ngspice", "-b", str(worker_spice)],
                    cwd=str(task.sim_dir),
                    env=env,
                    stderr=subprocess.STDOUT,
                    text=True,
                )
            except subprocess.CalledProcessError as exc:
                last_output = exc.output or ""
                has_error = True
                warnings.append(
                    f"Task {task.task_id} ({corner.label}) | Batch {batch_nr} | "
                    f"ngspice exited {exc.returncode} (see {debug_log.name})"
                )

            blocks = block_re.findall(last_output)
            if len(blocks) < needed:
                missing = needed - len(blocks)
                fail_count += missing
                skip_reasons["missing_block"] += missing
                has_error = True
                warnings.append(
                    f"Task {task.task_id} ({corner.label}) | Batch {batch_nr} | "
                    f"Expected {needed} block(s), got {len(blocks)}"
                )

            deterministic_abort = False
            for idx, block in enumerate(blocks):
                if len(valid_rows) >= task.target_runs or fail_count >= task.max_failures:
                    break

                result: dict = {}
                parse_failed = False
                for line in block.strip().splitlines():
                    if "=" not in line:
                        continue
                    raw_name, raw_val = line.split("=", 1)
                    name = raw_name.strip()
                    val_str = raw_val.strip()

                    if not is_valid_param_name(name):
                        has_error = True
                        warnings.append(
                            f"Task {task.task_id} ({corner.label}) | B{batch_nr} R{idx} | "
                            f"Ignored non-parameter line: {line.strip()!r}"
                        )
                        continue

                    try:
                        val_f = float(val_str)
                        if not math.isfinite(val_f):
                            raise ValueError("non-finite")
                        result[name] = val_f
                    except ValueError as exc:
                        has_error = True
                        parse_failed = True
                        warnings.append(
                            f"Task {task.task_id} ({corner.label}) | B{batch_nr} R{idx} | "
                            f"Var '{name}' raw={val_str!r}: {exc}"
                        )

                if parse_failed or not result:
                    fail_count += 1
                    skip_reasons["parse_or_nan"] += 1
                    continue

                hard_skip, spec_fail = evaluate_spec_rules(result, task.filter_rules)
                if hard_skip:
                    fail_count += 1
                    skip_reasons[hard_skip] += 1
                    continue

                if spec_fail and task.retry_spec_fails:
                    fail_count += 1
                    skip_reasons[spec_fail] += 1
                    if task.target_runs == 1:
                        sig = tuple(sorted((k, str(v)) for k, v in result.items()))
                        if prev_rejected_sig == sig:
                            deterministic_abort = True
                            has_error = True
                            warnings.append(
                                f"Task {task.task_id} ({corner.label}) | "
                                f"Deterministic spec failure repeated ({spec_fail}); stopping."
                            )
                            break
                        prev_rejected_sig = sig
                    continue

                row = {
                    "pvt_corner": corner.label,
                    "process": corner.process_disp,
                    "temp": corner.temp_disp,
                    "vdd": corner.vdd_disp,
                    **corner.extra_params,
                    **result,
                }
                for k in row:
                    if k not in fieldnames:
                        fieldnames.append(k)
                valid_rows.append(row)

            if deterministic_abort:
                break

        if len(valid_rows) < task.target_runs and fail_count >= task.max_failures:
            has_error = True
            warnings.append(
                f"Task {task.task_id} ({corner.label}) | Reached max_failures={task.max_failures} "
                f"with {len(valid_rows)}/{task.target_runs} valid runs."
            )

        if valid_rows and fieldnames:
            with part_csv.open("w", newline="", encoding="utf-8") as fh:
                writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter=";", restval="")
                writer.writeheader()
                writer.writerows(valid_rows)

        if has_error:
            lines = [
                f"=== Task {task.task_id} ({corner.label}) Debug Log ===",
                f"Last Seed: {last_seed} | Valid: {len(valid_rows)}/{task.target_runs} | Skipped: {fail_count}",
                "Skip breakdown:",
                *(f"  - {r}: {c}" for r, c in skip_reasons.items()),
                "Warnings / Errors:",
                *(f"  - {w}" for w in warnings),
                "\n=== Last Generated .control Block ===",
                last_control,
                "\n=== Last Full ngspice Output ===",
                last_output or "<No output captured>",
            ]
            debug_log.write_text("\n".join(lines) + "\n", encoding="utf-8")

    finally:
        worker_spice.unlink(missing_ok=True)

    return WorkerResult(
        corner_label=corner.label,
        part_file=part_csv,
        warnings=warnings,
        skipped=fail_count,
        skip_reasons=dict(skip_reasons),
        valid_count=len(valid_rows),
        target_runs=task.target_runs,
    )


# ---------------------------------------------------------------------------
# Failure Root-Cause Rule Mining
# ---------------------------------------------------------------------------
def _column_is_numeric(values: list) -> bool:
    non_empty = [v for v in values if v not in (None, "")]
    if len(non_empty) < 5:
        return False
    try:
        nums = [float(v) for v in non_empty]
    except (ValueError, TypeError):
        return False
    return len(set(nums)) >= 5


def _score_predicates(
    sub_fail: list[dict],
    passed_rows: list[dict],
    input_cols: list[str],
    min_coverage: float,
    max_pass_share: float,
    min_fail_count: int,
) -> list[dict]:
    n_fail, n_pass = len(sub_fail), len(passed_rows)
    preds: list[dict] = []

    for col in input_cols:
        f_raw = [r.get(col) for r in sub_fail]
        p_raw = [r.get(col) for r in passed_rows]

        if _column_is_numeric(f_raw + p_raw):
            f = np.array([_to_float_or_nan(v) for v in f_raw], dtype=float)
            p = np.array([_to_float_or_nan(v) for v in p_raw], dtype=float)
            f_ok, p_ok = np.isfinite(f), np.isfinite(p)
            if f_ok.sum() < min_fail_count:
                continue
            uniq = np.unique(f[f_ok])
            if len(uniq) > 12:
                uniq = np.quantile(uniq, np.linspace(0, 1, 12))
            if len(uniq) < 2:
                continue

            for thr in (uniq[:-1] + uniq[1:]) / 2.0:
                for op_str, f_part, p_part in (("<=", f <= thr, p <= thr), (">", f > thr, p > thr)):
                    f_mask = f_part & f_ok
                    fail_n = int(f_mask.sum())
                    if fail_n < min_fail_count:
                        continue
                    cov = fail_n / n_fail
                    if cov < min_coverage:
                        continue
                    pass_n = int((p_part & p_ok).sum())
                    sup_pass = (pass_n / n_pass) if n_pass else 0.0
                    if n_pass and sup_pass > max_pass_share:
                        continue
                    preds.append({
                        "col": col, "op": op_str, "thr": float(thr),
                        "text": f"{col} {op_str} {thr:.4g}",
                        "fail_n": fail_n, "pass_n": pass_n,
                        "coverage": cov, "support_pass": sup_pass,
                        "lift": cov / max(sup_pass, 1e-6),
                        "score": cov * (cov - sup_pass),
                        "mask": f_mask.tolist(),
                    })
        else:
            f_str = [str(v) for v in f_raw if v not in (None, "")]
            p_str = [str(v) for v in p_raw if v not in (None, "")]
            if not f_str:
                continue
            f_cnt, p_cnt = Counter(f_str), Counter(p_str)
            for val, fail_n in f_cnt.items():
                if fail_n < min_fail_count:
                    continue
                cov = fail_n / n_fail
                if cov < min_coverage:
                    continue
                pass_n = p_cnt.get(val, 0)
                sup_pass = (pass_n / n_pass) if n_pass else 0.0
                if n_pass and sup_pass > max_pass_share:
                    continue
                preds.append({
                    "col": col, "op": "==", "thr": val,
                    "text": f"{col} == '{val}'",
                    "fail_n": fail_n, "pass_n": pass_n,
                    "coverage": cov, "support_pass": sup_pass,
                    "lift": cov / max(sup_pass, 1e-6),
                    "score": cov * (cov - sup_pass),
                    "mask": [str(v) == val for v in f_raw],
                })
    return preds


def extract_failure_rules(
    failed_rows: list[dict],
    passed_rows: list[dict],
    input_cols: list[str],
    failure_reason_col: str = FAILURE_REASON_COL,
    max_rules: int = 6,
    min_coverage: float = 0.10,
    max_pass_share: float = 0.25,
    min_fail_count: int = 2,
    stop_coverage: float = 0.85,
) -> list[dict]:
    n_fail = len(failed_rows)
    if n_fail == 0:
        return []

    explained = [False] * n_fail
    rules: list[dict] = []

    for _ in range(max_rules):
        sub_fail = [failed_rows[i] for i in range(n_fail) if not explained[i]]
        if len(sub_fail) < min_fail_count:
            break

        preds = _score_predicates(sub_fail, passed_rows, input_cols, min_coverage, max_pass_share, min_fail_count)
        if not preds:
            break
        best = max(preds, key=lambda d: d["score"])

        matched: list[int] = []
        sub_i = 0
        for gi in range(n_fail):
            if explained[gi]:
                continue
            if best["mask"][sub_i]:
                matched.append(gi)
            sub_i += 1

        reasons = Counter(
            str(failed_rows[i].get(failure_reason_col, "")).strip()
            for i in matched
            if str(failed_rows[i].get(failure_reason_col, "")).strip()
        )
        rules.append({
            "text": best["text"],
            "col": best["col"],
            "op": best["op"],
            "thr": best["thr"],
            "fail_n": best["fail_n"],
            "pass_n": best["pass_n"],
            "coverage": len(matched) / n_fail,
            "support_pass": best["support_pass"],
            "lift": best["lift"],
            "top_reason": reasons.most_common(1)[0][0] if reasons else "",
            "matched_indices": matched,
        })
        for gi in matched:
            explained[gi] = True
        if sum(explained) / n_fail >= stop_coverage:
            break

    return rules


# ---------------------------------------------------------------------------
# Plotting (Lazy Matplotlib Import for Headless Safety)
# ---------------------------------------------------------------------------
def _get_pyplot(interactive: bool):
    import matplotlib
    if not interactive or (os.name != "nt" and not os.environ.get("DISPLAY") and sys.platform != "darwin"):
        matplotlib.use("Agg", force=True)
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    return plt, FuncFormatter


def _lookup_metric_values(rows: list[dict], var: str) -> list[float]:
    vals: list[float] = []
    var_l = var.lower()
    for r in rows:
        raw = r.get(var, r.get(var_l))
        if raw not in (None, ""):
            try:
                vals.append(float(raw))
            except (ValueError, TypeError):
                pass
    return vals


def plot_histograms(plt, FuncFormatter, all_rows: list[dict], plot_specs: list[PlotSpec], save_path: Path, prefix: str = ""):
    valid_specs = [(s, _lookup_metric_values(all_rows, s.name)) for s in plot_specs]
    valid_specs = [(s, vals) for s, vals in valid_specs if vals]
    if not valid_specs:
        return None

    n_cols = 1 if len(valid_specs) == 1 else 2
    n_rows = math.ceil(len(valid_specs) / n_cols)
    fig, axs = plt.subplots(n_rows, n_cols, figsize=(7 * n_cols, 5.0 * n_rows), squeeze=False)
    axs = axs.flatten()

    for ax, (spec, vals) in zip(axs, valid_specs):
        data = np.array(vals, dtype=float)
        mean, std, vmin, vmax = data.mean(), data.std(), data.min(), data.max()
        scale, si_pfx, _ = get_si_scale(max(abs(vmin), abs(vmax)))
        s_data, s_mean, s_std = data / scale, mean / scale, std / scale

        bins = min(50, max(10, int(math.sqrt(data.size) * 2))) if data.size > 1 else 1
        ax.hist(s_data, bins=bins, color="#5b9bd5", edgecolor="#1f2937", alpha=0.85)
        ax.set_title(
            f"{prefix}{spec.name} (n={data.size}) | mean: {format_si(mean, spec.unit)}, std: {format_si(std, spec.unit)}\n"
            f"min: {format_si(vmin, spec.unit)} | max: {format_si(vmax, spec.unit)}",
            fontsize=9.5, pad=8,
        )
        u_lbl = f"{si_pfx}{spec.unit}"
        ax.set_xlabel(f"{spec.name} [{u_lbl}]" if u_lbl else spec.name, fontsize=9)
        ax.set_ylabel("Count", fontsize=9)

        ymax = ax.get_ylim()[1]
        ax.axvline(s_mean, color="#15803d", linewidth=2)
        ax.text(s_mean, ymax * 0.95, "Mean", color="#15803d", rotation=90, va="top", ha="center", fontsize=8)

        if s_std > 0:
            for mult in (1, 2, 3):
                for sign, ha in ((1, "right"), (-1, "left")):
                    pos = s_mean + sign * mult * s_std
                    ax.axvline(pos, color="#dc2626", linestyle="--", linewidth=1)
                    ax.text(pos, ymax * (1 - 0.1 * mult), f"{'+' if sign > 0 else '-'}{mult}σ",
                            color="#dc2626", rotation=90, va="top", ha=ha, fontsize=8)
            step = s_std / 2.0
            ticks = np.arange(s_mean - 4 * s_std, s_mean + 4 * s_std + step * 0.5, step)
            ax.set_xticks(ticks)
            dec = max(0, min(6, -math.floor(math.log10(step)) + 1))
            ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _, d=dec: f"{x:.{d}f}"))
        else:
            ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.3f}".rstrip("0").rstrip(".")))

        for op_str, thresh in spec.rules:
            ax.axvline(thresh / scale, color="#ea580c", linestyle=":", linewidth=1.8, label=f"fail {op_str} {format_si(thresh, spec.unit)}")
        if spec.rules:
            ax.legend(fontsize=7.5, loc="upper right")

        plt.setp(ax.get_xticklabels(), rotation=35, ha="right", rotation_mode="anchor", fontsize=8.5)
        ax.grid(True, axis="y", linestyle="--", alpha=0.35)

    for ax in axs[len(valid_specs):]:
        ax.axis("off")

    fig.tight_layout(pad=2.0, h_pad=3.0, w_pad=2.0)
    fig.savefig(save_path, dpi=150)
    return fig


def plot_pvt_comparison(plt, rows_by_corner: dict[str, list[dict]], corner_order: list[str], plot_specs: list[PlotSpec], save_path: Path):
    if not plot_specs:
        return None
    n_cols = 1 if len(plot_specs) == 1 else 2
    n_rows = math.ceil(len(plot_specs) / n_cols)
    fig_w = max(7 * n_cols, min(22, 0.55 * len(corner_order) * n_cols + 6))
    fig, axs = plt.subplots(n_rows, n_cols, figsize=(fig_w, 5.0 * n_rows), squeeze=False)
    axs = axs.flatten()

    plotted = 0
    for spec in plot_specs:
        labels, means, stds, mins, maxs, all_vals = [], [], [], [], [], []
        for c in corner_order:
            vals = _lookup_metric_values(rows_by_corner.get(c, []), spec.name)
            if vals:
                arr = np.array(vals, dtype=float)
                labels.append(c)
                means.append(arr.mean())
                stds.append(arr.std())
                mins.append(arr.min())
                maxs.append(arr.max())
                all_vals.extend(vals)
        if not all_vals:
            continue

        ax = axs[plotted]
        all_arr = np.array(all_vals, dtype=float)
        scale, si_pfx, _ = get_si_scale(max(abs(all_arr.min()), abs(all_arr.max())))
        x = np.arange(len(labels))
        s_means = np.array(means) / scale
        s_stds = np.array(stds) / scale
        s_mins = np.array(mins) / scale
        s_maxs = np.array(maxs) / scale

        is_mc = any(s > 0 for s in stds) or any(len(rows_by_corner.get(lbl, [])) > 1 for lbl in labels)
        if is_mc:
            ax.vlines(x, s_mins, s_maxs, color="steelblue", linewidth=1.6, alpha=0.8, label="Min–Max")
            ax.vlines(x, s_means - s_stds, s_means + s_stds, color="navy", linewidth=4.5, alpha=0.7, label="Mean ± 1σ")
            ax.plot(x, s_means, "o", color="crimson", markersize=5.5, zorder=5, label="Mean")
        else:
            ax.plot(x, s_means, "o-", color="steelblue", linewidth=1.8, markersize=6)
            for xi, yi, raw_v in zip(x, s_means, means):
                ax.annotate(format_si(raw_v), (xi, yi), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=7.5)

        for op_str, thresh in spec.rules:
            ax.axhline(thresh / scale, color="#ea580c", linestyle="--", linewidth=1.5, label=f"fail {op_str} {format_si(thresh, spec.unit)}")
        if is_mc or spec.rules:
            ax.legend(fontsize=8, loc="best")

        ax.set_title(
            f"PVT: {spec.name} ({len(labels)} corners, n={all_arr.size}) | "
            f"min: {format_si(all_arr.min(), spec.unit)} | max: {format_si(all_arr.max(), spec.unit)}",
            fontsize=9.5, pad=8,
        )
        u_lbl = f"{si_pfx}{spec.unit}"
        ax.set_ylabel(f"{spec.name} [{u_lbl}]" if u_lbl else spec.name, fontsize=9)
        ax.set_xticks(x)
        ax.set_xticklabels(labels, rotation=40, ha="right", fontsize=8)
        ax.grid(True, axis="y", linestyle="--", alpha=0.4)
        plotted += 1

    if plotted == 0:
        plt.close(fig)
        return None
    for ax in axs[plotted:]:
        ax.axis("off")

    fig.tight_layout(pad=2.0, h_pad=3.0, w_pad=2.0)
    fig.savefig(save_path, dpi=150)
    return fig


def plot_status_results(
    plt,
    rows_by_corner: dict[str, list[dict]],
    corner_order: list[str],
    status_cols: list[str],
    save_path: Path,
    plot_type: str = "auto",
):
    if not status_cols:
        return None
    mode = ("bar" if len(corner_order) > 1 else "pie") if plot_type == "auto" else plot_type

    n_cols = 1 if len(status_cols) == 1 else 2
    n_rows = math.ceil(len(status_cols) / n_cols)
    fig_w = max(7 * n_cols, min(22, 0.55 * len(corner_order) * n_cols + 6)) if mode == "bar" else 7 * n_cols
    fig, axs = plt.subplots(n_rows, n_cols, figsize=(fig_w, 5.0 * n_rows), squeeze=False)
    axs = axs.flatten()

    palette = {PASS_STR: "#2ca02c", FAIL_STR: "#d62728"}
    fallback = ["#1f77b4", "#ff7f0e", "#9467bd", "#8c564b"]

    plotted = 0
    for col in status_cols:
        corner_counts: dict[str, Counter] = {}
        statuses: set[str] = set()
        for c in corner_order:
            vals = [
                str(r.get(col, r.get(col.lower(), ""))).strip().upper()
                for r in rows_by_corner.get(c, [])
            ]
            vals = [v for v in vals if v]
            if vals:
                cnt = Counter(vals)
                corner_counts[c] = cnt
                statuses.update(cnt.keys())
        if not corner_counts:
            continue

        ordered = [s for s in (PASS_STR, FAIL_STR) if s in statuses] + sorted(statuses - {PASS_STR, FAIL_STR})
        colors = [palette.get(s, fallback[i % len(fallback)]) for i, s in enumerate(ordered)]
        total_n = sum(sum(c.values()) for c in corner_counts.values())
        passed_n = sum(c.get(PASS_STR, 0) for c in corner_counts.values())
        failed_n = sum(c.get(FAIL_STR, 0) for c in corner_counts.values())
        rate = (passed_n / total_n * 100.0) if total_n else 0.0

        ax = axs[plotted]
        title = f"{col} (n={total_n}) | pass rate: {rate:.1f}%\npassed: {passed_n} | failed: {failed_n}"

        if mode == "bar":
            x = np.arange(len(corner_order))
            width = 0.75 / max(1, len(ordered))
            for idx, st in enumerate(ordered):
                counts = [corner_counts.get(c, Counter()).get(st, 0) for c in corner_order]
                offset = (idx - (len(ordered) - 1) / 2.0) * width
                bars = ax.bar(x + offset, counts, width=width, label=st, color=colors[idx], edgecolor="black")
                ax.bar_label(bars, padding=2, fontsize=8)
            ax.set_xticks(x)
            ax.set_xticklabels(corner_order)
            plt.setp(ax.get_xticklabels(), rotation=35, ha="right", rotation_mode="anchor", fontsize=8.5)
            ax.grid(axis="y", linestyle="--", alpha=0.45)
            ax.legend(fontsize=8)
            ymax = ax.get_ylim()[1]
            if ymax > 0:
                ax.set_ylim(0, ymax * 1.15)
        else:
            items = [(st, sum(corner_counts.get(c, Counter()).get(st, 0) for c in corner_order), clr)
                     for st, clr in zip(ordered, colors)]
            items = [it for it in items if it[1] > 0]
            ax.pie(
                [it[1] for it in items],
                labels=[it[0] for it in items],
                colors=[it[2] for it in items],
                autopct=lambda pct: f"{pct:.1f}%\n({round(pct / 100.0 * total_n)})",
                startangle=90,
                wedgeprops={"edgecolor": "black", "linewidth": 0.8},
                textprops={"fontsize": 8.5},
            )
        ax.set_title(title, fontsize=9.5, pad=8)
        plotted += 1

    if plotted == 0:
        plt.close(fig)
        return None
    for ax in axs[plotted:]:
        ax.axis("off")

    fig.tight_layout(pad=2.0, h_pad=3.0, w_pad=2.0)
    fig.savefig(save_path, dpi=150)
    return fig


def plot_failure_analysis(
    plt,
    rows_by_corner: dict[str, list[dict]],
    corner_order: list[str],
    metric_cols: list[str],
    save_path: Path,
    csv_save_path: Path | None = None,
    target_status_col: str = ROW_STATUS_COL,
    max_table_rows: int = 15,
    max_rules: int = 6,
):
    excluded_cols = set(metric_cols) | {target_status_col, FAILURE_REASON_COL, "corner", "pvt_corner"}

    passed_rows, failed_rows = [], []
    for corner in corner_order:
        for r in rows_by_corner.get(corner, []):
            row_copy = {**r, "corner": r.get("corner", corner)}
            status = str(row_copy.get(target_status_col, row_copy.get(target_status_col.lower(), ""))).strip().upper()
            if status == FAIL_STR:
                failed_rows.append(row_copy)
            elif status == PASS_STR:
                passed_rows.append(row_copy)

    if not failed_rows:
        return None

    all_keys = {k for r in (failed_rows + passed_rows) for k in r}
    input_cols = [c for c in sorted(all_keys) if c not in excluded_cols]

    rules = extract_failure_rules(
        failed_rows, passed_rows, input_cols,
        failure_reason_col=FAILURE_REASON_COL,
        max_rules=max_rules,
    )

    rule_cols = list(dict.fromkeys(r["col"] for r in rules))
    table_param_cols = (rule_cols[:3] or input_cols[:3])
    table_param_cols = [c for c in table_param_cols if c != "corner"]

    if csv_save_path:
        ordered = (
            ["corner"]
            + rule_cols
            + [c for c in input_cols if c not in rule_cols]
            + [FAILURE_REASON_COL]
            + [c for c in metric_cols if c != FAILURE_REASON_COL]
        )
        ordered = [f for f in dict.fromkeys(ordered) if f in all_keys]
        with csv_save_path.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=ordered, delimiter=";", extrasaction="ignore")
            writer.writeheader()
            writer.writerows(failed_rows)

    # Sort failed rows by highest-priority matched rule in O(N log N)
    priority_map: dict[int, int] = {}
    for ri, rule in enumerate(rules):
        for gi in rule["matched_indices"]:
            priority_map.setdefault(id(failed_rows[gi]), ri)
    display_rows = sorted(failed_rows, key=lambda r: priority_map.get(id(r), 999))[:max_table_rows]

    col_headers = ["#", "Corner", *table_param_cols, "Failure Reason"]
    table_data, row_lines = [], []
    for idx, r in enumerate(display_rows, 1):
        raw_reason = str(r.get(FAILURE_REASON_COL, "")).strip()
        if raw_reason:
            reason = "\n".join(p.strip() for p in raw_reason.split("|") if p.strip())
        else:
            failed_metrics = [
                c.removesuffix(f"_{STATUS_SUFFIX}")
                for c in metric_cols
                if is_status_col(c) and c not in (target_status_col, FAILURE_REASON_COL)
                and str(r.get(c, "")).strip().upper() == FAIL_STR
            ]
            reason = "\n".join(failed_metrics) if failed_metrics else "N/A"

        cells = [str(idx), str(r.get("corner", "N/A"))]
        for p in table_param_cols:
            v = r.get(p, "N/A")
            try:
                cells.append(f"{float(v):.4g}")
            except (ValueError, TypeError):
                cells.append(str(v))
        cells.append(reason)
        table_data.append(cells)
        row_lines.append(max(c.count("\n") + 1 for c in cells))

    col_chars = [
        max(max(len(line) for line in str(row[c]).split("\n")) for row in [col_headers, *table_data])
        for c in range(len(col_headers))
    ]
    width_ratio = max(1.6, sum(col_chars) / 26.0)
    fig_h = max(5.2, 0.38 * len(display_rows) + 2.8)
    fig, (ax_rules, ax_tbl) = plt.subplots(1, 2, figsize=(16, fig_h), gridspec_kw={"width_ratios": [1.0, width_ratio]})

    total_runs = len(failed_rows) + len(passed_rows)
    fail_pct = (len(failed_rows) / total_runs * 100.0) if total_runs else 0.0
    headline = (
        f"Primary cause: {rules[0]['text']} ({rules[0]['coverage']*100:.1f}% of failures, lift {rules[0]['lift']:.1f}x)"
        if rules else "No dominant input rule isolated."
    )
    fig.suptitle(
        f"Failure Root-Cause Analysis: {target_status_col}\n"
        f"{len(failed_rows)}/{total_runs} failed ({fail_pct:.1f}%) — {headline}",
        fontsize=11, fontweight="bold", y=0.98,
    )

    # Left Panel: Dynamically Spaced Rule Cards
    ax_rules.axis("off")
    ax_rules.set_title("Ranked Failure Causes", fontsize=10, fontweight="bold", pad=10)
    if rules:
        step = min(0.24, 0.92 / len(rules))
        for i, r in enumerate(rules):
            y_top = 0.96 - i * step
            box_h = step * 0.86
            rect = plt.Rectangle(
                (0.0, y_top - box_h), 1.0, box_h,
                transform=ax_rules.transAxes,
                facecolor="#fde8e8" if i == 0 else "#f3f4f6",
                edgecolor="#d62728" if i == 0 else "#cbd5e1",
                linewidth=1.2 if i == 0 else 0.8,
                alpha=0.75, zorder=0,
            )
            ax_rules.add_patch(rect)
            ax_rules.text(0.03, y_top - 0.015, f"#{i+1}  {r['text']}",
                          fontsize=9.5, fontweight="bold", color="#111827", va="top", transform=ax_rules.transAxes)
            ax_rules.text(
                0.03, y_top - box_h * 0.42,
                f"Covers {r['coverage']*100:.0f}% of failures ({r['fail_n']} fail / {r['pass_n']} pass) | Lift {r['lift']:.1f}x",
                fontsize=8.2, color="#374151", va="top", transform=ax_rules.transAxes,
            )
            if r["top_reason"]:
                short = r["top_reason"].split("|")[0][:68]
                ax_rules.text(0.03, y_top - box_h * 0.72, f"Observed: {short}",
                              fontsize=7.8, color="#6b7280", style="italic", va="top", transform=ax_rules.transAxes)
    else:
        ax_rules.text(0.5, 0.5, "No dominant input rule isolated", ha="center", va="center", fontsize=10)

    # Right Panel: Failed Runs Table
    ax_tbl.axis("off")
    tbl = ax_tbl.table(cellText=table_data, colLabels=col_headers, loc="center", cellLoc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.5)
    tbl.auto_set_column_width(col=list(range(len(col_headers))))

    base_h = tbl[0, 0].get_height() * 1.45
    primary_col = rules[0]["col"] if rules else None
    for (r_idx, c_idx), cell in tbl.get_celld().items():
        cell.set_edgecolor("#d1d5db")
        cell.PAD = 0.05
        if r_idx == 0:
            cell.set_height(base_h)
            cell.set_facecolor("#1f2937")
            cell.set_text_props(color="white", weight="bold")
        else:
            cell.set_height(base_h * (0.75 + 0.55 * row_lines[r_idx - 1]))
            if r_idx % 2 == 1:
                cell.set_facecolor("#f9fafb")
            if c_idx == len(col_headers) - 1:
                cell.get_text().set_ha("left")
            if primary_col and 2 <= c_idx < 2 + len(table_param_cols) and table_param_cols[c_idx - 2] == primary_col:
                cell.set_facecolor("#fde8e8")

    tbl_title = f"Failed Runs (top {len(display_rows)} of {len(failed_rows)} by cause priority)"
    if csv_save_path:
        tbl_title += f"\nFull CSV: {csv_save_path.name}"
    ax_tbl.set_title(tbl_title, fontsize=9.5, pad=8)

    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(save_path, dpi=150)
    return fig


def render_all_plots(
    all_rows: list[dict],
    rows_by_corner: dict[str, list[dict]],
    corner_order: list[str],
    metric_cols: list[str],
    plot_specs: list[PlotSpec],
    run_results_dir: Path,
    netlist_name: str,
    status_plot_type: str = "auto",
    show_plots: bool = True,
):
    plt, FuncFormatter = _get_pyplot(interactive=show_plots)

    status_cols = [c for c in metric_cols if is_status_col(c) and c != FAILURE_REASON_COL]
    if ROW_STATUS_COL in status_cols:
        status_cols = [ROW_STATUS_COL] + [c for c in status_cols if c != ROW_STATUS_COL]

    figs = []
    if plot_specs:
        if len(corner_order) > 1:
            p = run_results_dir / f"{netlist_name}_pvt_comparison.svg"
            f = plot_pvt_comparison(plt, rows_by_corner, corner_order, plot_specs, p)
            if f:
                print(f"Saved PVT comparison -> {p}")
                figs.append(f)

        if len(all_rows) > 1:
            p = run_results_dir / f"{netlist_name}_histograms.svg"
            prefix = "Pooled PVT+MC: " if len(corner_order) > 1 else ""
            f = plot_histograms(plt, FuncFormatter, all_rows, plot_specs, p, prefix=prefix)
            if f:
                print(f"Saved histograms -> {p}")
                figs.append(f)

    if status_cols:
        p = run_results_dir / f"{netlist_name}_status.svg"
        f = plot_status_results(plt, rows_by_corner, corner_order, status_cols, p, plot_type=status_plot_type)
        if f:
            print(f"Saved status plot -> {p}")
            figs.append(f)

        fail_svg = run_results_dir / f"{netlist_name}_failure_analysis.svg"
        fail_csv = run_results_dir / f"{netlist_name}_failed_rows.csv"
        f = plot_failure_analysis(plt, rows_by_corner, corner_order, metric_cols, fail_svg, fail_csv)
        if f:
            print(f"Saved failure analysis -> {fail_svg}")
            print(f"Saved failed rows CSV  -> {fail_csv}")
            figs.append(f)

    if show_plots and figs:
        plt.show()
    else:
        for f in figs:
            plt.close(f)


# ---------------------------------------------------------------------------
# Summary, History Lookup & CLI
# ---------------------------------------------------------------------------
def print_terminal_summary(
    rows_by_corner: dict[str, list[dict]],
    corner_order: list[str],
    metric_cols: list[str],
    plot_specs: list[PlotSpec],
    skipped_by_corner: Counter | None = None,
):
    print("\n=== PVT / MC SUMMARY ===")
    numeric_cols = [c for c in metric_cols if not is_status_col(c)]
    specs = plot_specs or [PlotSpec(c) for c in numeric_cols]

    for lbl in corner_order:
        c_rows = rows_by_corner.get(lbl, [])
        parts = []
        for s in specs:
            vals = _lookup_metric_values(c_rows, s.name)
            if not vals:
                parts.append(f"{s.name}=N/A")
                continue
            arr = np.array(vals, dtype=float)
            if arr.size == 1:
                parts.append(f"{s.name}={format_si(arr[0], s.unit)}")
            else:
                parts.append(
                    f"{s.name}={format_si(arr.mean(), s.unit)} "
                    f"[{format_si(arr.min(), s.unit)} .. {format_si(arr.max(), s.unit)}]"
                )

        pass_str = ""
        if any(ROW_STATUS_COL in r for r in c_rows):
            passed = sum(1 for r in c_rows if str(r.get(ROW_STATUS_COL, "")).strip().upper() == PASS_STR)
            pass_str = f", pass={passed}/{len(c_rows)}"
        skip_str = f", skip={skipped_by_corner[lbl]}" if skipped_by_corner is not None else ""
        print(f"  [{lbl}] (n={len(c_rows)}{skip_str}{pass_str}): " + " | ".join(parts))


def find_latest_results_dir(
    results_root: Path,
    netlist_name: str,
    sim_name: str | None = None,
) -> tuple[Path, Path, str]:
    if not results_root.is_dir():
        raise FileNotFoundError(f"Results directory not found: {results_root}")
    ts_re = re.compile(r"^(.+)_(\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2})$")
    preferred: list[tuple[str, Path, Path, str]] = []
    fallback: list[tuple[str, Path, Path, str]] = []
    for entry in results_root.iterdir():
        if not entry.is_dir():
            continue
        m = ts_re.match(entry.name)
        if not m:
            continue
        prefix, ts = m.group(1), m.group(2)
        csv_candidates = [
            entry / f"{prefix}_mc_results.csv",
            entry / f"{netlist_name}_mc_results.csv",
            *sorted(entry.glob("*_mc_results.csv")),
        ]
        csv_path = next((p for p in csv_candidates if p.is_file()), None)
        if not csv_path:
            continue
        file_prefix = csv_path.name[: -len("_mc_results.csv")]
        if sim_name and prefix == sim_name:
            preferred.append((ts, entry, csv_path, file_prefix))
        elif prefix == netlist_name or prefix.startswith(f"{netlist_name}_"):
            fallback.append((ts, entry, csv_path, file_prefix))
        elif not sim_name:
            fallback.append((ts, entry, csv_path, file_prefix))
    pool = preferred or fallback
    if not pool:
        target = sim_name or netlist_name
        raise FileNotFoundError(f"No completed run found for '{target}' in {results_root}")
    pool.sort(key=lambda item: item[0], reverse=True)
    _, best_dir, best_csv, best_prefix = pool[0]
    return best_dir, best_csv, best_prefix


def write_pvt_summary_csv(
    out_path: Path,
    corners: list[PvtCorner],
    rows_by_corner: dict[str, list[dict]],
    extra_param_names: list[str],
    numeric_cols: list[str],
    has_row_status: bool,
    nr_mc_sims: int,
    skipped_by_corner: Counter,
):
    fields = ["pvt_corner", "process", "temp", "vdd", *extra_param_names, "n_valid", "n_skipped"]
    if has_row_status:
        fields.extend(["n_passed", "n_failed", "pass_rate_pct"])
    for mc in numeric_cols:
        fields.extend([f"{mc}_mean", f"{mc}_std", f"{mc}_min", f"{mc}_max"] if nr_mc_sims > 1 else [mc])

    summary_rows = []
    for cfg in corners:
        c_rows = rows_by_corner.get(cfg.label, [])
        srow = {
            "pvt_corner": cfg.label,
            "process": cfg.process_disp,
            "temp": cfg.temp_disp,
            "vdd": cfg.vdd_disp,
            **cfg.extra_params,
            "n_valid": len(c_rows),
            "n_skipped": skipped_by_corner[cfg.label],
        }
        if has_row_status:
            n_pass = sum(1 for r in c_rows if str(r.get(ROW_STATUS_COL, "")).strip().upper() == PASS_STR)
            n_fail = sum(1 for r in c_rows if str(r.get(ROW_STATUS_COL, "")).strip().upper() == FAIL_STR)
            srow.update({
                "n_passed": n_pass,
                "n_failed": n_fail,
                "pass_rate_pct": f"{(n_pass / len(c_rows) * 100.0):.2f}" if c_rows else "nan",
            })
        for mc in numeric_cols:
            vals = _lookup_metric_values(c_rows, mc)
            if not vals:
                if nr_mc_sims > 1:
                    srow[f"{mc}_mean"] = srow[f"{mc}_std"] = srow[f"{mc}_min"] = srow[f"{mc}_max"] = "nan"
                else:
                    srow[mc] = "nan"
            elif nr_mc_sims > 1:
                arr = np.array(vals, dtype=float)
                srow[f"{mc}_mean"] = f"{arr.mean():.6g}"
                srow[f"{mc}_std"] = f"{arr.std():.6g}"
                srow[f"{mc}_min"] = f"{arr.min():.6g}"
                srow[f"{mc}_max"] = f"{arr.max():.6g}"
            else:
                srow[mc] = f"{vals[0]:.6g}"
        summary_rows.append(srow)

    with out_path.open("w", newline="", encoding="utf-8") as sf:
        writer = csv.DictWriter(sf, fieldnames=fields, delimiter=";")
        writer.writeheader()
        writer.writerows(summary_rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run parallel ngspice Monte Carlo / PVT sweeps or re-plot saved results."
    )
    parser.add_argument("netlist", help="Path to schematic or netlist (e.g. simulations/tb.sch or tb.spice)")
    parser.add_argument("-s", "--show", action="store_true", help="Skip simulation and re-plot the latest saved run.")
    parser.add_argument("-w", "--workers", type=int, default=None, help="Override **nr_workers from netlist.")
    parser.add_argument("-n", "--runs", type=int, default=None, help="Override **nr_mc_sims (runs per corner).")
    parser.add_argument("--max-failures", type=int, default=None, help="Override **max_failures per worker task.")
    parser.add_argument("--seed", type=int, default=None, help="Fixed RNG seed for reproducible runs.")
    parser.add_argument("--retry-spec-fails", action="store_true", help="Retry spec-failing runs instead of logging them as FAILED.")
    parser.add_argument("--no-plot", action="store_true", help="Save SVG plots without opening GUI windows (headless-safe).")
    parser.add_argument("--dry-run", action="store_true", help="Print detected PVT corners, rules, and task plan without running ngspice.")
    parser.add_argument("--status-plot", choices=["auto", "bar", "pie"], default="auto", help="Status chart style.")
    parser.add_argument("--name", type=str, default=None, help="Override simulation name prefix (overrides **sim_name).")
    return parser.parse_args()


def run_show_mode(args: argparse.Namespace, spice_path: Path, results_root: Path, netlist_name: str):
    sim_name = None
    if args.name:
        sim_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", args.name.strip()).strip("_") or None
    elif spice_path.is_file():
        sim_name = parse_str_directive(spice_path.read_text(encoding="utf-8"), "sim_name")
    try:
        run_results_dir, latest_csv, file_prefix = find_latest_results_dir(results_root, netlist_name, sim_name=sim_name)
    except FileNotFoundError as exc:
        print(f"Error: {exc}")
        sys.exit(1)

    print(f"Info: Loading latest results from {run_results_dir}")
    snapshot = run_results_dir / f"{file_prefix}_netlist_snapshot.spice"
    if not snapshot.is_file():
        snapshot = run_results_dir / f"{netlist_name}_netlist_snapshot.spice"
    netlist_text = (
        spice_path.read_text(encoding="utf-8") if spice_path.is_file()
        else (snapshot.read_text(encoding="utf-8") if snapshot.is_file() else "")
    )

    plot_specs, filter_rules, extra_names, netlist_corners = [], {}, [], []
    if netlist_text:
        corners, extra_names, _ = parse_pvt_config(netlist_text)
        netlist_corners = [c.label for c in corners]
        plot_specs, filter_rules = parse_plot_config(netlist_text)

    with latest_csv.open("r", newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter=";")
        fieldnames = list(reader.fieldnames or [])
        all_rows = list(reader)

    if not all_rows:
        print(f"Error: Empty CSV file: {latest_csv}")
        sys.exit(1)

    meta_cols = {"pvt_corner", "process", "temp", "vdd", *extra_names}
    metric_cols = [c for c in fieldnames if c not in meta_cols]

    # Backfill status columns if CSV predates status tracking
    if filter_rules and not any(is_status_col(c) for c in metric_cols):
        for row in all_rows:
            numeric_row = {c: _to_float_or_nan(row.get(c)) for c in metric_cols if not is_status_col(c)}
            evaluate_spec_rules(numeric_row, filter_rules)
            for k, v in numeric_row.items():
                if is_status_col(k):
                    row[k] = v
                    if k not in metric_cols:
                        metric_cols.append(k)

    if not plot_specs:
        plot_specs = [PlotSpec(c) for c in metric_cols if not is_status_col(c)]

    rows_by_corner: dict[str, list[dict]] = {}
    csv_corners: list[str] = []
    for row in all_rows:
        lbl = row.get("pvt_corner", "nominal")
        if lbl not in rows_by_corner:
            rows_by_corner[lbl] = []
            csv_corners.append(lbl)
        rows_by_corner[lbl].append(row)

    corner_order = [c for c in netlist_corners if c in rows_by_corner] + [c for c in csv_corners if c not in netlist_corners]
    print_terminal_summary(rows_by_corner, corner_order, metric_cols, plot_specs)
    render_all_plots(
        all_rows, rows_by_corner, corner_order, metric_cols, plot_specs,
        run_results_dir, file_prefix, status_plot_type=args.status_plot, show_plots=not args.no_plot,
    )
    print(f"\nResults folder: {run_results_dir}")


def main():
    args = parse_args()
    t0 = time.time()

    input_path = Path(args.netlist).resolve()
    netlist_name = input_path.stem
    sim_dir = input_path.parent
    spice_path = input_path.with_suffix(".spice")
    results_root = sim_dir / "results"

    if args.show:
        run_show_mode(args, spice_path, results_root, netlist_name)
        return

    if not spice_path.is_file():
        print(f"Error: Netlist file not found: {spice_path}")
        sys.exit(1)

    netlist_text = spice_path.read_text(encoding="utf-8")

    nr_workers, _ = parse_int_directive(netlist_text, "nr_workers", DEFAULT_WORKERS)
    nr_mc_sims, _ = parse_int_directive(netlist_text, "nr_mc_sims", DEFAULT_MC_SIMS)
    max_failures, _ = parse_int_directive(netlist_text, "max_failures", DEFAULT_MAX_FAILURES)
    sim_name_dir = parse_str_directive(netlist_text, "sim_name")
    if args.name:
        sim_name_dir = re.sub(r"[^A-Za-z0-9_.-]+", "_", args.name.strip()).strip("_") or sim_name_dir

    if args.workers is not None:
        nr_workers = max(1, args.workers)
    if args.runs is not None:
        nr_mc_sims = max(1, args.runs)
    if args.max_failures is not None:
        max_failures = max(1, args.max_failures)

    corners, extra_names, pvt_enabled = parse_pvt_config(netlist_text)
    plot_specs, filter_rules = parse_plot_config(netlist_text)
    run_prefix = resolve_run_prefix(netlist_name, sim_name_dir, len(corners), nr_mc_sims)

    total_target = len(corners) * nr_mc_sims
    mode_desc = f"{len(corners)} PVT corner(s) x {nr_mc_sims} run(s)" if pvt_enabled else f"Single corner ({corners[0].label}) x {nr_mc_sims} MC run(s)"
    print(f"Info: Simulation '{run_prefix}' | {mode_desc} = {total_target} target runs | workers={nr_workers}")

    if filter_rules:
        rule_str = ", ".join(f"{v} ({' OR '.join(f'{op}{t:g}' for op, t in r)})" for v, r in filter_rules.items())
        print(f"Info: Spec rules: {rule_str}")

    if args.dry_run:
        print("\n=== DRY RUN PREVIEW ===")
        print(f"  Output folder prefix: {run_prefix}_<YYYY-MM-DD_HH-MM-SS>")
        for idx, c in enumerate(corners, 1):
            _, warns = apply_pvt_to_netlist(netlist_text, c)
            warn_txt = f"  [WARN: {'; '.join(warns)}]" if warns else ""
            print(f"  {idx:3d}. {c.label}{warn_txt}")
        print(f"\nPlot metrics: {', '.join(f'{s.name} [{s.unit}]' if s.unit else s.name for s in plot_specs) or '(none)'}")
        return

    run_ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_results_dir = results_root / f"{run_prefix}_{run_ts}"
    run_results_dir.mkdir(parents=True, exist_ok=True)
    print(f"Info: Results folder -> {run_results_dir}")

    (run_results_dir / f"{run_prefix}_netlist_snapshot.spice").write_text(netlist_text, encoding="utf-8")

    base_seed = args.seed if args.seed is not None else (int(t0 * 1000) % 2_147_483_646 + 1)
    # Chunk large MC runs (<= 25 runs/task) for live terminal progress & balanced worker load across slow corners
    min_chunks_for_progress = math.ceil(nr_mc_sims / 25) if nr_mc_sims > 25 else 1
    tasks_per_corner = max(min_chunks_for_progress, min(nr_mc_sims, math.ceil(nr_workers / len(corners))))
    tasks_per_corner = max(1, min(nr_mc_sims, tasks_per_corner))
    tasks: list[WorkerTask] = []
    for c in corners:
        for count in chunk_counts(nr_mc_sims, tasks_per_corner):
            tasks.append(
                WorkerTask(
                    task_id=len(tasks),
                    target_runs=count,
                    base_seed=base_seed,
                    base_netlist=netlist_text,
                    netlist_name=run_prefix,
                    sim_dir=sim_dir,
                    run_results_dir=run_results_dir,
                    corner=c,
                    filter_rules=filter_rules,
                    max_failures=max_failures,
                    retry_spec_fails=args.retry_spec_fails,
                )
            )

    pool_size = min(nr_workers, len(tasks))
    worker_results: list[WorkerResult] = []
    with Pool(pool_size) as pool:
        for done_idx, res in enumerate(pool.imap_unordered(run_worker, tasks), 1):
            worker_results.append(res)
            elapsed = time.time() - t0
            print(
                f"  [{done_idx:>{len(str(len(tasks)))}}/{len(tasks)}] {res.corner_label} | "
                f"valid={res.valid_count}/{res.target_runs} | skip={res.skipped} | {elapsed:.1f}s"
            )

    all_warnings: list[str] = []
    total_skipped = 0
    total_skip_reasons: Counter = Counter()
    skipped_by_corner: Counter = Counter()
    all_rows: list[dict] = []
    merged_fields: list[str] = []

    for res in worker_results:
        all_warnings.extend(res.warnings)
        total_skipped += res.skipped
        skipped_by_corner[res.corner_label] += res.skipped
        total_skip_reasons.update(res.skip_reasons)
        if res.part_file.is_file():
            with res.part_file.open("r", newline="", encoding="utf-8") as pf:
                reader = csv.DictReader(pf, delimiter=";")
                for fn in reader.fieldnames or []:
                    if fn not in merged_fields:
                        merged_fields.append(fn)
                all_rows.extend(reader)
            res.part_file.unlink()

    if all_warnings:
        err_log = run_results_dir / f"{run_prefix}_parse_errors.log"
        err_log.write_text("\n".join(all_warnings) + "\n", encoding="utf-8")
        print(f"Logged {len(all_warnings)} warning(s) -> {err_log}")

    print(f"\nCollected {len(all_rows)}/{total_target} valid runs | Skipped: {total_skipped}")
    if total_skip_reasons:
        print("Skip breakdown -> " + ", ".join(f"{k}: {v}" for k, v in total_skip_reasons.most_common()))

    if not all_rows or not merged_fields:
        print(f"Error: No valid simulation results collected. Check logs in {run_results_dir}")
        sys.exit(1)

    final_csv = run_results_dir / f"{run_prefix}_mc_results.csv"
    with final_csv.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=merged_fields, delimiter=";", restval="")
        writer.writeheader()
        writer.writerows(all_rows)

    meta_cols = {"pvt_corner", "process", "temp", "vdd", *extra_names}
    metric_cols = [c for c in merged_fields if c not in meta_cols]
    numeric_cols = [c for c in metric_cols if not is_status_col(c)]

    rows_by_corner: dict[str, list[dict]] = {c.label: [] for c in corners}
    for row in all_rows:
        rows_by_corner.setdefault(row["pvt_corner"], []).append(row)

    summary_csv = run_results_dir / f"{run_prefix}_pvt_summary.csv"
    write_pvt_summary_csv(
        summary_csv, corners, rows_by_corner, extra_names, numeric_cols,
        has_row_status=(ROW_STATUS_COL in metric_cols),
        nr_mc_sims=nr_mc_sims,
        skipped_by_corner=skipped_by_corner,
    )

    corner_order = [c.label for c in corners]
    print_terminal_summary(rows_by_corner, corner_order, metric_cols, plot_specs, skipped_by_corner)

    render_all_plots(
        all_rows, rows_by_corner, corner_order, metric_cols, plot_specs,
        run_results_dir, run_prefix, status_plot_type=args.status_plot, show_plots=not args.no_plot,
    )

    runtime = int(time.time() - t0)
    print(f"\nResults CSV    : {final_csv}")
    print(f"PVT Summary CSV: {summary_csv}")
    print(f"Runtime        : {runtime // 3600:02d}:{(runtime % 3600) // 60:02d}:{runtime % 60:02d}")


if __name__ == "__main__":
    main()