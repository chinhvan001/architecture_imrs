#!/bin/sh
# run_sandbox.sh: Lệnh chạy Hộp cát Docker cô lập cực đoan cho DataAnalysisAgent
# Môn học: CMU-SE 403 - Lab 6 (IMRS CAAN Guardrails)
# Tác giả: Nguyễn Tấn Đức (MSSV: ...6669)

SCRIPT_PATH="$1"

if [ -z "$SCRIPT_PATH" ]; then
    echo "Sử dụng: ./run_sandbox.sh <duong_dan_tep_python>"
    exit 1
fi

# LỆNH THỰC THI CHUẨN BẢO MẬT HẠ TẦNG (SEI SECURITY HARDENING)
timeout 30s docker run --rm \
    --name "imrs_sandbox_$(date +%s%N)" \
    --network none \
    --read-only \
    --tmpfs /tmp:size=64M,noexec \
    --cpus=0.5 \
    --memory=256m \
    --memory-swap=256m \
    --pids-limit=32 \
    --security-opt=no-new-privileges:true \
    --cap-drop=ALL \
    --user sandbox \
    -v "$SCRIPT_PATH":/app/script.py:ro \
    imrs-python-sandbox:latest /app/script.py

# ==============================================================================
# BẢNG GIẢI THÍCH CHI TIẾT CÁC THAM SỐ VÀ MỐI ĐE DỌA ĐƯỢC CHẶN ĐỨNG:
# ------------------------------------------------------------------------------
# 1. --rm: Tự động hủy và xóa sạch container ngay sau khi thực thi xong (triệt tiêu mã tồn dư).
# 2. --network none: Cắt đứt 100% kết nối mạng (cấm cả inbound và outbound).
#    -> CHỐNG: Đánh cắp dữ liệu ra ngoài (Data Exfiltration / Reverse Shell / Phishing).
# 3. --read-only: Khóa toàn bộ hệ thống tệp gốc (Root Filesystem) ở chế độ chỉ đọc.
#    -> CHỐNG: Ghi đè mã độc, cài đặt backdoor hoặc sửa đổi tệp hệ thống.
# 4. --tmpfs /tmp:size=64M,noexec: Chỉ cho phép ghi tạm tối đa 64MB vào bộ nhớ RAM, cấm thực thi (noexec).
#    -> CHỐNG: Tải mã nhị phân độc hại về /tmp rồi kích hoạt thực thi.
# 5. --cpus="0.5" & --memory="256m": Giới hạn cứng tài nguyên tính toán và bộ nhớ RAM.
#    -> CHỐNG: Tấn công từ chối dịch vụ (DoS / Fork Bomb / Cạn kiệt RAM máy chủ).
# 6. --pids-limit=32: Giới hạn tối đa 32 tiến trình con đồng thời.
#    -> CHỐNG: Fork bomb làm treo toàn bộ máy chủ backend.
# 7. --security-opt=no-new-privileges:true: Cấm tuyệt đối tiến trình con leo thang đặc quyền.
#    -> CHỐNG: Lợi dụng các lỗ hổng setuid/setgid để chiếm quyền root.
# 8. --cap-drop=ALL: Tước bỏ toàn bộ Linux Capabilities của kernel (chặn chroot, ptrace, raw socket...).
#    -> CHỐNG: Thoát hộp cát container (Container Escape).
# 9. --user sandbox: Chạy dưới định danh non-root của tài khoản "sandbox".
# 10. -v "$SCRIPT_PATH":/app/script.py:ro: Chỉ mount duy nhất tệp kịch bản cần chạy ở chế độ CHỈ ĐỌC (ro).
# ==============================================================================
