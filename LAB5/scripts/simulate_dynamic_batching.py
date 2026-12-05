#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
simulate_dynamic_batching.py
Mô phỏng bất đồng bộ (asyncio) cơ chế Dynamic Batching cho LLM Serving Gateway.
Chỉ sử dụng thư viện chuẩn của Python (Standard Library: asyncio, time, random, statistics).
Môn học: CMU-SE 403 - Lab 5 (IMRS System)
Tác giả: Nguyễn Văn Chinh (MSSV: 29211165254)
"""

import argparse
import asyncio
import time
import random
from typing import List, Dict, Any, Optional
import statistics

# Tham số cấu hình thử nghiệm
# Tải giờ cao điểm: 100 bác sĩ, 1 req / 30s -> Tốc độ đến trung bình = 3.33 req/s
# Khoảng thời gian giữa 2 yêu cầu đến theo phân phối Poisson (Exponential inter-arrival time) = 1 / 3.33 = 0.30 giây.
ARRIVAL_RATE = 3.33  # req / s
NUM_REQUESTS = 40    # Số yêu cầu thử nghiệm trong phiên mô phỏng

# Thời gian thực thi GPU theo kích thước lô (giả định chuẩn đề bài)
# 1 req: 0.40s | 4 reqs: 0.60s | 8 reqs: 0.90s
def get_gpu_execution_time(batch_size: int) -> float:
    if batch_size <= 1:
        return 0.40
    elif batch_size <= 4:
        # Nội suy tuyến tính giữa lô 1 và lô 4: 0.40s -> 0.60s
        return 0.40 + (batch_size - 1) * (0.20 / 3)
    elif batch_size <= 8:
        # Nội suy tuyến tính giữa lô 4 và lô 8: 0.60s -> 0.90s
        return 0.60 + (batch_size - 4) * (0.30 / 4)
    else:
        return 0.90 + (batch_size - 8) * 0.08

class RequestItem:
    def __init__(self, req_id: int, arrive_time: float):
        self.req_id = req_id
        self.arrive_time = arrive_time
        self.batch_assigned_time: float = 0.0
        self.finish_time: float = 0.0
        self.event = asyncio.Event()

class DynamicBatcherSimulator:
    def __init__(self, max_batch_size: int, max_wait_ms: float):
        self.max_batch_size = max_batch_size
        self.max_wait_time = max_wait_ms / 1000.0  # chuyển đổi sang giây
        self.queue: asyncio.Queue[RequestItem] = asyncio.Queue()
        self.processed_requests: List[RequestItem] = []
        self.batch_sizes_recorded: List[int] = []
        self.is_running = True
        self.gpu_lock = asyncio.Lock()

    async def worker_loop(self):
        """Vòng lặp gom lô động của BatchScheduler"""
        while self.is_running or not self.queue.empty():
            if self.queue.empty():
                await asyncio.sleep(0.005)
                continue

            batch: List[RequestItem] = []
            # Lấy yêu cầu đầu tiên của lô
            first_item = await self.queue.get()
            batch.append(first_item)
            start_wait = time.time()

            # Tiếp tục gom các yêu cầu tiếp theo cho đến khi đủ MAX_BATCH_SIZE hoặc hết MAX_WAIT_TIME
            while len(batch) < self.max_batch_size:
                time_left = self.max_wait_time - (time.time() - start_wait)
                if time_left <= 0:
                    break
                try:
                    item = await asyncio.wait_for(self.queue.get(), timeout=time_left)
                    batch.append(item)
                except asyncio.TimeoutError:
                    break

            # Ghi nhận kích thước lô
            actual_batch_size = len(batch)
            self.batch_sizes_recorded.append(actual_batch_size)
            batch_assigned = time.time()
            for it in batch:
                it.batch_assigned_time = batch_assigned

            # Mô phỏng đẩy lô vào GPU thực thi (được bảo vệ bởi GPU Lock)
            async with self.gpu_lock:
                exec_time = get_gpu_execution_time(actual_batch_size)
                await asyncio.sleep(exec_time)
                finish_t = time.time()
                for it in batch:
                    it.finish_time = finish_t
                    it.event.set()
                    self.processed_requests.append(it)

    async def submit_request(self, req: RequestItem):
        await self.queue.put(req)
        await req.event.wait()

async def run_simulation(
    max_batch_size: int,
    max_wait_ms: float,
    scenario_name: str,
    seed: int | None = 42,
):
    print(f"\n" + "-" * 75)
    print(f"KỊCH BẢN: {scenario_name}")
    print(f"Cấu hình: MAX_BATCH_SIZE = {max_batch_size} | MAX_WAIT_TIME = {max_wait_ms} ms | SEED = {seed}")
    print(f"Tải đến: {ARRIVAL_RATE} req/s ({NUM_REQUESTS} yêu cầu thử nghiệm)")
    print("-" * 75)

    rng = random.Random(seed)
    simulator = DynamicBatcherSimulator(max_batch_size, max_wait_ms)
    worker_task = asyncio.create_task(simulator.worker_loop())

    requests: List[RequestItem] = []
    start_sim_time = time.time()

    async def client_producer():
        for i in range(1, NUM_REQUESTS + 1):
            req = RequestItem(i, time.time())
            requests.append(req)
            asyncio.create_task(simulator.submit_request(req))
            # Khoảng cách giữa 2 yêu cầu theo phân phối Poisson xấp xỉ
            delay = rng.expovariate(ARRIVAL_RATE)
            await asyncio.sleep(delay)

    await client_producer()

    # Đợi tất cả yêu cầu hoàn thành
    for r in requests:
        await r.event.wait()

    simulator.is_running = False
    await worker_task

    # Tính toán các chỉ số thống kê
    total_time = time.time() - start_sim_time
    wait_times_ms = [(r.batch_assigned_time - r.arrive_time) * 1000 for r in simulator.processed_requests]
    total_latencies_ms = [(r.finish_time - r.arrive_time) * 1000 for r in simulator.processed_requests]

    avg_wait = statistics.mean(wait_times_ms)
    avg_latency = statistics.mean(total_latencies_ms)
    p95_latency = statistics.quantiles(total_latencies_ms, n=20)[18] if len(total_latencies_ms) >= 20 else max(total_latencies_ms)
    avg_batch = statistics.mean(simulator.batch_sizes_recorded)
    effective_throughput = len(requests) / total_time

    print(f">> KẾT QUẢ ĐO LƯỜNG:")
    print(f"  • Kích thước lô thực tế trung bình: {avg_batch:.2f} reqs / batch")
    print(f"  • Thời gian chờ gom lô trung bình:   {avg_wait:.1f} ms")
    print(f"  • Độ trễ toàn trình trung bình:     {avg_latency:.1f} ms ({avg_latency/1000:.2f}s)")
    print(f"  • Độ trễ phân vị p95:               {p95_latency:.1f} ms ({p95_latency/1000:.2f}s)")
    print(f"  • Thông lượng thực tế đạt được:     {effective_throughput:.2f} req/s")
    print(f"  • Thỏa mãn ASR-PERF-01 (TTFT <= 1.5s): {'ĐẠT XUẤT SẮC' if p95_latency <= 1500 else 'KHÔNG ĐẠT (VI PHẠM)'}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Mô phỏng Dynamic Batching cho LLM Serving Gateway (Lab 5 IMRS)."
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed cho kết quả mô phỏng lặp lại được (mặc định: 42).",
    )
    args = parser.parse_args()

    print("=" * 75)
    print("MÔ PHỎNG HIỆU NĂNG THỜI GIAN THỰC: DYNAMIC BATCHING CHO LLM SERVING")
    print("Môn học: CMU-SE 403 - Lab 5 (IMRS System)")
    print("=" * 75)

    async def main():
        # Kịch bản 1: Không gom lô (Batch 1, tức thì)
        await run_simulation(max_batch_size=1, max_wait_ms=0, scenario_name="Không gom lô (Batch 1 - Nguy cơ quá tải)", seed=args.seed)
        # Kịch bản 2: Gom lô chuẩn IMRS (Batch 4, MAX_WAIT = 50ms)
        await run_simulation(max_batch_size=4, max_wait_ms=50, scenario_name="Chuẩn kiến trúc IMRS (Batch 4, MAX_WAIT = 50ms)", seed=args.seed)
        # Kịch bản 3: Gom lô lớn (Batch 8, MAX_WAIT = 500ms)
        await run_simulation(max_batch_size=8, max_wait_ms=500, scenario_name="Gom lô lớn (Batch 8, MAX_WAIT = 500ms - Đánh đổi độ trễ)", seed=args.seed)

    asyncio.run(main())
