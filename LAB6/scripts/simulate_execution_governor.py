#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
simulate_execution_governor.py
Mô phỏng máy trạng thái Execution Governor (Hạ tầng Guardrails cho hệ đa tác nhân CAAN).
Chỉ sử dụng thư viện chuẩn của Python (Standard Library only: time, enum, typing).
Môn học: CMU-SE 403 - Lab 6 (IMRS CAAN)
Tác giả: Nguyễn Văn Chinh (MSSV: 29211165254)
"""

from enum import Enum
import time
from typing import Callable, Dict, Any, List

class GovernorState(Enum):
    INITIALIZED = "INITIALIZED"
    EXECUTING = "EXECUTING"
    PAUSED_HITL = "PAUSED_AWAITING_DOCTOR_APPROVAL"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    TERMINATED_MAX_LOOPS = "TERMINATED_MAX_LOOPS_EXCEEDED"
    TERMINATED_TOKEN_BUDGET = "TERMINATED_TOKEN_BUDGET_EXCEEDED"
    TERMINATED_TIMEOUT = "TERMINATED_TIMEOUT_EXCEEDED"

class ExecutionGovernor:
    def __init__(
        self,
        max_loops: int = 5,
        max_token_budget: int = 8000,
        timeout_seconds: float = 30.0,
        max_retries: int = 3,
    ):
        self.max_loops = max_loops
        self.max_token_budget = max_token_budget
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        
        self.current_loop = 0
        self.consumed_tokens = 0
        self.start_time = 0.0
        self.state = GovernorState.INITIALIZED
        self.audit_log: List[str] = []

    def start_session(self, task_description: str):
        self.start_time = time.time()
        self.state = GovernorState.EXECUTING
        self.current_loop = 0
        self.consumed_tokens = 0
        self.log(f"Bắt đầu phiên điều phối: '{task_description}'")

    def log(self, message: str):
        elapsed = time.time() - self.start_time if self.start_time > 0 else 0.0
        entry = f"[{elapsed:.2f}s][State: {self.state.value}][Loop: {self.current_loop}] {message}"
        self.audit_log.append(entry)
        print(f"  {entry}")

    def pre_step_check(self, estimated_tokens: int) -> bool:
        """Kiểm tra chốt chặn hạ tầng trước mỗi bước lặp của Agent"""
        self.current_loop += 1
        
        # 1. Kiểm tra giới hạn số vòng lặp tối đa
        if self.current_loop > self.max_loops:
            self.state = GovernorState.TERMINATED_MAX_LOOPS
            self.log(f"[NGẮT CƯỠNG BỨC] Vượt quá giới hạn lặp tối đa MAX_LOOPS={self.max_loops}! Ngăn chặn DoS/Cạn kiệt GPU VRAM.")
            return False

        # 2. Kiểm tra giới hạn ngân sách token
        if (self.consumed_tokens + estimated_tokens) > self.max_token_budget:
            self.state = GovernorState.TERMINATED_TOKEN_BUDGET
            self.log(f"[NGẮT CƯỠNG BỨC] Ngân sách token vượt trần ({self.consumed_tokens + estimated_tokens} > {self.max_token_budget})!")
            return False

        # 3. Kiểm tra giới hạn thời gian thực thi (Timeout)
        elapsed = time.time() - self.start_time
        if elapsed > self.timeout_seconds:
            self.state = GovernorState.TERMINATED_TIMEOUT
            self.log(f"[NGẮT CƯỠNG BỨC] Quá thời gian chờ tối đa ({elapsed:.2f}s > {self.timeout_seconds}s)!")
            return False

        return True

    def post_step_update(self, actual_tokens_used: int):
        self.consumed_tokens += actual_tokens_used
        self.log(f"Hoàn thành bước lặp. Token tiêu thụ bước này: {actual_tokens_used}. Tổng tích lũy: {self.consumed_tokens}/{self.max_token_budget}")

    def request_human_approval(self, action_description: str) -> bool:
        """Cơ chế Human-in-the-loop: Tạm dừng tiến trình chờ bác sĩ duyệt"""
        self.state = GovernorState.PAUSED_HITL
        self.log(f"[HUMAN-IN-THE-LOOP] Tạm dừng hành động ghi: '{action_description}'. Chờ bác sĩ xác nhận trên Web UI...")
        # Giả lập bác sĩ kiểm tra và bấm xác nhận
        print(f"    --> [Web UI] Bác sĩ Nguyễn Văn A bấm: [ĐỒNG Ý XÁC NHẬN]")
        self.state = GovernorState.EXECUTING
        self.log(f"[HUMAN-IN-THE-LOOP] Bác sĩ đã phê duyệt. Tiếp tục thực thi!")
        return True

    def mark_completed(self):
        self.state = GovernorState.COMPLETED
        self.log(f"[HOÀN THÀNH AN TOÀN] Toàn bộ tác vụ đã kết thúc hợp lệ trong giới hạn kiểm soát.")

    def execute_with_retry(self, fn: Callable[[], Any], base_delay: float = 0.1) -> Dict[str, Any]:
        """Thực thi tác vụ với cơ chế Exponential Backoff và chuyển sang FAILED khi hết số lần thử lại."""
        delays: List[float] = []
        last_error: Exception | None = None

        for attempt in range(1, self.max_retries + 1):
            try:
                result = fn()
                return {
                    "success": True,
                    "result": result,
                    "delays": delays,
                    "attempts": attempt,
                }
            except Exception as exc:
                last_error = exc
                if attempt < self.max_retries:
                    delay = base_delay * (2 ** (attempt - 1))
                    delays.append(delay)
                    self.log(
                        f"[RETRY {attempt}/{self.max_retries}] Lỗi ngoại vi: {exc}. "
                        f"Chờ {delay:.2f}s (exponential backoff)..."
                    )
                    time.sleep(delay)

        self.state = GovernorState.FAILED
        self.log(
            f"[FAILED] Đã thử lại tối đa {self.max_retries} lần nhưng vẫn lỗi ({last_error}). "
            f"Thông báo cho bác sĩ kiểm tra và xử lý thủ công."
        )
        return {
            "success": False,
            "result": None,
            "delays": delays,
            "error": str(last_error) if last_error else "Unknown error",
            "attempts": self.max_retries,
        }

# ==============================================================================
# CHẠY 3 KỊCH BẢN THỬ NGHIỆM ĐỐI CHỨNG
# ==============================================================================
if __name__ == "__main__":
    print("=" * 80)
    print("MÔ PHỎNG MÁY TRẠNG THÁI EXECUTION GOVERNOR - LAB 6 IMRS")
    print("=" * 80)

    # Kịch bản 1: Luồng thành công bình thường (Happy Path)
    print("\n--- [KỊCH BẢN 1: TÁC VỤ BÌNH THƯỜNG - KẾT THÚC TRONG 3 VÒNG LẶP] ---")
    gov1 = ExecutionGovernor(max_loops=5, max_token_budget=8000)
    gov1.start_session("Tóm tắt bệnh án BN 104, tra tương tác thuốc, đề xuất lịch tái khám")
    
    # Bước 1: Gọi SummaryAgent
    if gov1.pre_step_check(estimated_tokens=1200):
        time.sleep(0.05)
        gov1.post_step_update(1150)
        
    # Bước 2: Gọi DrugInteractionAgent
    if gov1.pre_step_check(estimated_tokens=800):
        time.sleep(0.05)
        gov1.post_step_update(780)
        
    # Bước 3: Gọi SchedulingAgent (Cần Human-in-the-loop)
    if gov1.pre_step_check(estimated_tokens=600):
        gov1.request_human_approval("Đặt lịch tái khám vào ngày 28/11/2026 tại Khoa Tim mạch")
        time.sleep(0.05)
        gov1.post_step_update(590)
        gov1.mark_completed()

    # Kịch bản 2: Công cụ lỗi liên tục gây lặp vô hạn (Infinite Loop Attack / Bug)
    print("\n--- [KỊCH BẢN 2: CÔNG CỤ NGOẠI VI LỖI LIÊN TỤC - CHỐNG LẶP VÔ HẠN (MAX_LOOPS)] ---")
    gov2 = ExecutionGovernor(max_loops=5, max_token_budget=8000)
    gov2.start_session("Kiểm tra tương tác thuốc (API CSDL thuốc bị ngắt kết nối)")
    
    for attempt in range(1, 10):
        if not gov2.pre_step_check(estimated_tokens=500):
            print(f"    --> [Hạ tầng Guardrails kích hoạt]: Chặn đứng vòng lặp tại lần thứ {attempt}. Giải phóng GPU VRAM!")
            break
        time.sleep(0.02)
        gov2.log(f"Agent nhận lỗi HTTP 503 từ Drug API. LLM quyết định thử lại...")
        gov2.post_step_update(480)

    # Kịch bản 3: Tấn công hoặc Prompt phình to làm cạn kiệt ngân sách Token
    print("\n--- [KỊCH BẢN 3: TẤN CÔNG BÙNG NỔ CONTEXT - CHỐNG CẠN KIỆT TOKEN BUDGET] ---")
    gov3 = ExecutionGovernor(max_loops=5, max_token_budget=3000) # Đặt trần nhỏ 3000 tokens
    gov3.start_session("Phân tích dữ liệu xét nghiệm với bảng số liệu cực lớn")
    
    if gov3.pre_step_check(estimated_tokens=1500):
        gov3.post_step_update(1400)
    if gov3.pre_step_check(estimated_tokens=2000): # 1400 + 2000 = 3400 > 3000
        gov3.post_step_update(1800)
    else:
        print(f"    --> [Hạ tầng Guardrails kích hoạt]: Chặn đứng yêu cầu do vượt trần ngân sách token!")
