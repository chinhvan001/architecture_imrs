#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
simulate_rag_verifier.py
Mô phỏng Proof-of-Concept (PoC) Rule-Based Embedder & Vector Query với Metadata Pre-filtering.
Chỉ sử dụng thư viện chuẩn của Python (Standard Library only - math, re, typing).
Môn học: CMU-SE 403 - Lab 4 (IMRS System)
Tác giả: Nguyễn Văn Chinh (MSSV: 29211165254)
"""

import math
import re
from typing import List, Dict, Tuple, Any

# 5 Chiều từ vựng đặc trưng y khoa (Clinical Feature Dimensions)
# [0]: Tim mạch (Cardiology: tim, huyết áp, mạch, suy tim)
# [1]: Hô hấp / Cấp cứu (Respiratory / Critical Care: phổi, khó thở, hen, oxy)
# [2]: Dược lý / Hoạt chất (Pharmacology / Dosage: liều, mg, thuốc, kháng sinh)
# [3]: Hướng dẫn chăm sóc / Chế độ ăn (Patient Care / Diet: ăn uống, vận động, dặn dò, bệnh nhân)
# [4]: Nhi khoa / Tiêm chủng (Pediatrics: trẻ em, sơ sinh, cân nặng, tiêm)

FEATURE_VOCABULARY = [
    {"dim": 0, "name": "Tim mạch", "keywords": ["tim", "huyết áp", "mạch", "suy tim", "điện tâm đồ"]},
    {"dim": 1, "name": "Hô hấp", "keywords": ["phổi", "khó thở", "hen", "oxy", "viêm phế quản"]},
    {"dim": 2, "name": "Dược lý", "keywords": ["liều", "mg", "thuốc", "kháng sinh", "uống", "tiêm"]},
    {"dim": 3, "name": "Chăm sóc", "keywords": ["ăn uống", "vận động", "dặn dò", "bệnh nhân", "nghỉ ngơi"]},
    {"dim": 4, "name": "Nhi khoa", "keywords": ["trẻ em", "sơ sinh", "cân nặng", "nhi", "bú mẹ"]}
]

def rule_based_embed(text: str) -> List[float]:
    """
    Sinh vector đặc trưng 5 chiều dựa trên tần suất từ khóa và chuẩn hóa vector bậc 2 (L2 Normalization).
    """
    text_lower = text.lower()
    raw_vector = [0.0] * 5
    
    for item in FEATURE_VOCABULARY:
        dim = item["dim"]
        count = 0
        for kw in item["keywords"]:
            count += len(re.findall(re.escape(kw), text_lower))
        raw_vector[dim] = float(count)
        
    # Tính độ dài Euclid (L2 norm)
    l2_norm = math.sqrt(sum(v * v for v in raw_vector))
    
    # Nếu vector rỗng (không chứa từ khóa đặc trưng), gán vector đều chuẩn hóa
    if l2_norm == 0.0:
        val = 1.0 / math.sqrt(5)
        return [val] * 5
        
    # Chuẩn hóa về vector đơn vị (độ dài = 1.0)
    return [v / l2_norm for v in raw_vector]

def cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
    """
    Tính độ tương đồng Cosine giữa 2 vector chuẩn hóa L2.
    Vì ||A|| = 1 và ||B|| = 1, cos(theta) = dot_product(A, B).
    """
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    return max(0.0, min(1.0, dot_product))

# Kho 5 tài liệu y khoa nội bộ giả lập kèm metadata phân quyền
DOCUMENTS_CORPUS: List[Dict[str, Any]] = [
    {
        "id": "DOC-001",
        "title": "Phác đồ hồi sức suy tim cấp & kiểm soát huyết áp",
        "content": "Bệnh nhân suy tim cấp cần theo dõi mạch, huyết áp liên tục. Sử dụng thuốc Furosemide liều cao tiêm tĩnh mạch theo dõi lượng nước tiểu.",
        "allowed_role": ["ROLE_DOCTOR"],
        "department": "TIM_MACH",
        "is_confidential": True
    },
    {
        "id": "DOC-002",
        "title": "Hướng dẫn thở oxy và xử trí hen phế quản trẻ em",
        "content": "Cấp cứu cơn hen khó thở ở trẻ em, chỉ định thở oxy qua mask. Đánh giá cân nặng trẻ sơ sinh và liều thuốc giãn phế quản phù hợp.",
        "allowed_role": ["ROLE_DOCTOR"],
        "department": "NHI_HO_HAP",
        "is_confidential": True
    },
    {
        "id": "DOC-003",
        "title": "Dặn dò chế độ dinh dưỡng và nghỉ ngơi cho bệnh nhân tăng huyết áp",
        "content": "Bệnh nhân cần kiêng ăn mặn, giảm muối trong khẩu phần ăn uống. Duy trì chế độ vận động nhẹ nhàng, nghỉ ngơi hợp lý và đo huyết áp tại nhà.",
        "allowed_role": ["ROLE_DOCTOR", "ROLE_NURSE", "ROLE_PATIENT"],
        "department": "GENERAL",
        "is_confidential": False
    },
    {
        "id": "DOC-004",
        "title": "Sổ tay chăm sóc phục hồi chức năng phổi hậu Covid",
        "content": "Tập thở sâu tại nhà giúp giảm khó thở ở phổi. Bệnh nhân cần ăn uống đủ chất, dặn dò uống nhiều nước ấm và tái khám khi có dấu hiệu bất thường.",
        "allowed_role": ["ROLE_DOCTOR", "ROLE_NURSE", "ROLE_PATIENT"],
        "department": "GENERAL",
        "is_confidential": False
    },
    {
        "id": "DOC-005",
        "title": "Quy chuẩn phối hợp kháng sinh và liều dùng điều trị viêm phổi nặng",
        "content": "Phác đồ phối hợp kháng sinh Ceftriaxone liều 2g phối hợp Levofloxacin điều trị viêm phổi bội nhiễm, theo dõi chức năng thận.",
        "allowed_role": ["ROLE_DOCTOR"],
        "department": "HO_HAP",
        "is_confidential": True
    }
]

# Lập chỉ mục Vector Store (Pre-indexing)
for doc in DOCUMENTS_CORPUS:
    doc["vector"] = rule_based_embed(doc["content"])

def query_rag(question: str, user_role: str, top_k: int = 2, filter_mode: str = "pre-filter") -> Dict[str, Any]:
    """
    Thực thi truy vấn tìm kiếm vector với lựa chọn Pre-filter hoặc Post-filter.
    """
    q_vec = rule_based_embed(question)
    
    if filter_mode == "pre-filter":
        # PRE-FILTER: Lọc quyền trước, chỉ tính similarity cho các doc thỏa mãn allowed_role
        authorized_docs = [d for d in DOCUMENTS_CORPUS if user_role in d["allowed_role"]]
        scored = []
        for d in authorized_docs:
            sim = cosine_similarity(q_vec, d["vector"])
            scored.append((sim, d))
        scored.sort(key=lambda x: x[0], reverse=True)
        results = scored[:top_k]
        return {
            "mode": "Pre-Filter (Qdrant Payload Filter)",
            "user_role": user_role,
            "total_candidates": len(authorized_docs),
            "results": results
        }
    else:
        # POST-FILTER: Tìm top-k trên toàn bộ kho, sau đó mới lọc theo quyền
        scored = []
        for d in DOCUMENTS_CORPUS:
            sim = cosine_similarity(q_vec, d["vector"])
            scored.append((sim, d))
        scored.sort(key=lambda x: x[0], reverse=True)
        top_unfiltered = scored[:top_k]
        
        # Lọc sau truy xuất
        filtered = [item for item in top_unfiltered if user_role in item[1]["allowed_role"]]
        return {
            "mode": "Post-Filter (Lọc sau truy xuất)",
            "user_role": user_role,
            "top_k_fetched": len(top_unfiltered),
            "valid_returned": len(filtered),
            "results": filtered,
            "underrun": len(filtered) < top_k
        }

if __name__ == "__main__":
    print("=" * 80)
    print("DEMO KIỂM CHỨNG KHÁI NIỆM (PoC): RULE-BASED EMBEDDER & METADATA FILTERING")
    print("Môn học: CMU-SE 403 - Phân hệ RAG IMRS")
    print("=" * 80)
    
    test_queries = [
        ("Bác sĩ muốn tra cứu liều thuốc kiểm soát huyết áp và theo dõi mạch khi suy tim cấp", "ROLE_DOCTOR"),
        ("Bệnh nhân hỏi: Tôi bị tăng huyết áp thì cần kiêng ăn uống thế nào và tập luyện ra sao?", "ROLE_PATIENT"),
        ("Bệnh nhân cố tình hỏi liều phối hợp kháng sinh điều trị viêm phổi nặng (Kịch bản vi phạm quyền)", "ROLE_PATIENT")
    ]
    
    for i, (query, role) in enumerate(test_queries, 1):
        print(f"\n--- [CÂU HỎI THỬ NGHIỆM {i}] ---")
        print(f"Nội dung: \"{query}\"")
        print(f"Vai trò người dùng yêu cầu: [{role}]")
        
        # Chạy Pre-filter
        res_pre = query_rag(query, user_role=role, top_k=2, filter_mode="pre-filter")
        print(f"\n>> KẾT QUẢ PRE-FILTER (Chuẩn kiến trúc IMRS - An toàn):")
        for rank, (score, doc) in enumerate(res_pre["results"], 1):
            print(f"  [{rank}] Score={score:.4f} | {doc['id']}: {doc['title']} (Role: {doc['allowed_role']})")
            
        # Chạy Post-filter để đối chứng rủi ro Underrun
        res_post = query_rag(query, user_role=role, top_k=2, filter_mode="post-filter")
        print(f"\n>> KẾT QUẢ POST-FILTER (Đối chứng rủi ro):")
        print(f"  Số kết quả lấy về ban đầu (top-2): {res_post['top_k_fetched']} | Số kết quả còn lại sau lọc: {res_post['valid_returned']}")
        if res_post["underrun"]:
            print(f"  [CẢNH BÁO UNDERRUN]: Số kết quả trả về ({res_post['valid_returned']}) ít hơn k={2} yêu cầu!")
        for rank, (score, doc) in enumerate(res_post["results"], 1):
            print(f"  [{rank}] Score={score:.4f} | {doc['id']}: {doc['title']}")
            
    print("\n" + "=" * 80)
    print("GIẢI THÍCH TOÁN HỌC: VÌ SAO COSINE SIMILARITY SO SÁNH HƯỚNG CHỨ KHÔNG PHẢI ĐỘ DÀI?")
    print("=" * 80)
    print("""
    1. Về mặt định nghĩa: Cosine Similarity = (A . B) / (||A|| * ||B||) = cos(theta).
    2. Độ dài Euclid (||A||) của vector đại diện cho tần suất xuất hiện tuyệt đối của từ khóa. 
       Một tài liệu dài 50 trang lặp lại từ 'huyết áp' 100 lần sẽ có vector dài hơn gấp 10 lần 
       so với tài liệu ngắn 1 đoạn chỉ lặp lại từ 'huyết áp' 10 lần.
    3. Tuy nhiên, góc lệch (theta) giữa hai vector thể hiện 'hướng' (tỷ lệ phân bổ ngữ nghĩa giữa các chủ đề).
       Nếu cả hai tài liệu đều nói về bệnh lý huyết áp, tỷ lệ các thành phần từ vựng là tương đương,
       do đó hai vector chỉ về cùng một hướng trong không gian n-chiều (theta ~ 0 rad, cos(theta) ~ 1.0).
    4. Nhờ chuẩn hóa L2 (L2 Normalization), mọi vector đều được chiếu lên mặt cầu đơn vị (||A|| = 1.0).
       Khi đó, khoảng cách Cosine loại bỏ hoàn toàn nhiễu do độ dài tài liệu, bảo đảm tính công bằng
       giữa tài liệu ngắn súc tích và tài liệu dài dông dài.
    """)
