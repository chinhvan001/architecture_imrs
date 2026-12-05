#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
simulate_ks_drift.py
Mô phỏng kiểm định Kolmogorov-Smirnov (K-S) hai mẫu để phát hiện Data Drift
trên luồng truy vấn lâm sàng (Clinical Queries) của hệ thống IMRS.
Chỉ sử dụng thư viện chuẩn của Python (Standard Library only: math, random, typing).
Môn học: CMU-SE 403 - Lab 7 (IMRS LLMOps)
Tác giả: Nguyễn Văn Chinh (MSSV: 29211165254)
"""

import math
import random
from typing import Any, Dict, Sequence


def _kolmogorov_smirnov_p_value(d_stat: float, n1: int, n2: int) -> float:
    """Tính xấp xỉ tiệm cận p-value cho kiểm định K-S hai mẫu."""
    if d_stat <= 0.0:
        return 1.0
    en = math.sqrt((n1 * n2) / (n1 + n2))
    lam = (en + 0.12 + 0.11 / en) * d_stat
    total = 0.0
    for k in range(1, 101):
        term = math.exp(-2.0 * (k * k) * (lam * lam))
        if k % 2 == 1:
            total += term
        else:
            total -= term
        if term < 1e-12:
            break
    p_value = 2.0 * total
    return max(0.0, min(1.0, p_value))


def ks_two_sample(
    sample_a: Sequence[float], sample_b: Sequence[float]
) -> Dict[str, Any]:
    """
    Thực hiện kiểm định Kolmogorov-Smirnov hai mẫu bằng thư viện chuẩn Python.

    Trả về dict gồm:
      - d_stat: khoảng cách cực đại giữa hai hàm phân phối tích lũy thực nghiệm (ECDF)
      - p_value: giá trị p tiệm cận
      - drifted: True nếu p_value < 0.05 và d_stat > 0.15
    """
    if not sample_a or not sample_b:
        raise ValueError("sample_a and sample_b must both be non-empty.")

    a = sorted(float(x) for x in sample_a)
    b = sorted(float(x) for x in sample_b)
    n1 = len(a)
    n2 = len(b)

    i = 0
    j = 0
    d_stat = 0.0

    while i < n1 and j < n2:
        val_a = a[i]
        val_b = b[j]
        if val_a < val_b:
            while i < n1 and a[i] == val_a:
                i += 1
        elif val_b < val_a:
            while j < n2 and b[j] == val_b:
                j += 1
        else:
            while i < n1 and a[i] == val_a:
                i += 1
            while j < n2 and b[j] == val_b:
                j += 1
        diff = abs((i / n1) - (j / n2))
        if diff > d_stat:
            d_stat = diff

    p_value = _kolmogorov_smirnov_p_value(d_stat, n1, n2)
    drifted = bool(p_value < 0.05 and d_stat > 0.15)
    return {
        "d_stat": d_stat,
        "p_value": p_value,
        "drifted": drifted,
    }


def main() -> int:
    rng = random.Random(42)
    baseline = [rng.gauss(120.0, 15.0) for _ in range(120)]
    stable = [rng.gauss(120.0, 15.0) for _ in range(120)]
    shifted = [rng.gauss(220.0, 15.0) for _ in range(120)]

    stable_res = ks_two_sample(baseline, stable)
    shifted_res = ks_two_sample(baseline, shifted)

    print("=" * 75)
    print("MÔ PHỎNG PHÁT HIỆN DATA DRIFT (KOLMOGOROV-SMIRNOV 2 MẪU) - LAB 7 IMRS")
    print("=" * 75)
    print(
        f"[Stable Clinical Queries]  d_stat={stable_res['d_stat']:.4f}, "
        f"p_value={stable_res['p_value']:.4f}, drifted={stable_res['drifted']}"
    )
    print(
        f"[Shifted Clinical Queries] d_stat={shifted_res['d_stat']:.4f}, "
        f"p_value={shifted_res['p_value']:.6e}, drifted={shifted_res['drifted']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
