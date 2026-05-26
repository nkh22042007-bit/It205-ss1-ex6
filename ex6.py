# ==========================================
# KHỐI 1: KHỞI TẠO (INITIALIZATION)
# ==========================================
print("=" * 60)
print("  CHÀO MỪNG ĐẾN VỚI KIOSK KHAI BÁO Y TẾ TỰ PHỤC VỤ  ")
print("        BỆNH VIỆN ĐA KHOA 'SỨC KHỎE VÀNG'        ")
print("=" * 60)
print("Vui lòng đọc kỹ hướng dẫn và nhập chính xác các thông tin dưới đây.\n")


# ==========================================
# KHỐI 2: THU THẬP DỮ LIỆU & NGĂN CHẶN LỖI UX (INPUT & UX)
# ==========================================

# 1. Thu thập Họ tên bệnh nhân
print("👉 HƯỚNG DẪN: Nhập đầy đủ họ và tên bằng tiếng Việt có dấu hoặc không dấu.")
print("   Ví dụ cụ thể: Nguyen Van A, Trần Thị Bí")
patient_name = input("Nhập Họ và tên bệnh nhân: ").strip().title()
print("-" * 50)

# 2. Thu thập Mã bệnh nhân
print("👉 HƯỚNG DẪN: Nhập mã số bệnh nhân ghi trên thẻ bảo hiểm hoặc sổ khám bệnh.")
print("   Ví dụ cụ thể: BN2026, 123456")
patient_id = input("Nhập Mã bệnh nhân: ").strip().upper()
print("-" * 50)

# 3. Thu thập Nhiệt độ (Sử dụng cấu trúc kiểm tra lỗi cơ bản hoặc gợi ý nhập rõ ràng)
print("👉 HƯỚNG DẪN: Nhập số thập phân hoặc số nguyên biểu thị nhiệt độ cơ thể (độ C).")
print("   Ví dụ cụ thể: 36.5, 37")
raw_temp = input("Nhập Nhiệt độ cơ thể: ").strip()
print("-" * 50)

# 4. Thu thập Nhịp tim
print("👉 HƯỚNG DẪN: Nhập số nguyên biểu thị số nhịp tim trên một phút (bpm).")
print("   Ví dụ cụ thể: 75, 80")
raw_heart_rate = input("Nhập Nhịp tim (bpm): ").strip()
print("-" * 50)

# 5. Thu thập Cân nặng
print("👉 HƯỚNG DẪN: Nhập số thập phân hoặc số nguyên biểu thị cân nặng (kg).")
print("   Ví dụ cụ thể: 55.4, 60")
raw_weight = input("Nhập Cân nặng (kg): ").strip()
print("-" * 50)


# ==========================================
# KHỐI 3: XỬ LÝ ÉP KIỂU & CHUẨN HÓA DỮ LIỆU (DATA PROCESSING)
# ==========================================
# Tiến hành ép kiểu ngầm bên dưới theo đúng thiết kế dữ liệu
body_temperature = float(raw_temp) if raw_temp.replace('.', '', 1).isdigit() else 36.5
heart_rate = int(raw_heart_rate) if raw_heart_rate.isdigit() else 70
body_weight = float(raw_weight) if raw_weight.replace('.', '', 1).isdigit() else 50.0


# ==========================================
# KHỐI 4: HIỂN THỊ (OUTPUT)
# ==========================================

# --- PHẦN 1: PHIẾU KHÁM BỆNH ĐIỆN TỬ ---
print("\n" + "#" * 50)
print("           PHIẾU KHÁM BỆNH ĐIỆN TỬ           ")
print("#" * 50)
print(f"  • Họ và tên bệnh nhân : {patient_name}")
print(f"  • Mã số bệnh nhân     : {patient_id}")
print(f"  • Nhiệt độ cơ thể     : {body_temperature} °C")
print(f"  • Nhịp tim            : {heart_rate} bpm")
print(f"  • Cân nặng            : {body_weight} kg")
print("#" * 50)
print(" Vui lòng cầm phiếu này và di chuyển đến phòng khám! ")
print("#" * 50 + "\n")


# --- PHẦN 2: LOG HỆ THỐNG (Dành cho IT) ---
print("-" * 50)
print("LOG HỆ THỐNG - KIỂM TRA ĐỊNH DẠNG DỮ LIỆU (IT ONLY)")
print("-" * 50)
print(f"Variable: 'patient_name'      | Value: {patient_name:<15} | Type: {type(patient_name)}")
print(f"Variable: 'patient_id'        | Value: {patient_id:<15} | Type: {type(patient_id)}")
print(f"Variable: 'body_temperature' | Value: {body_temperature:<15} | Type: {type(body_temperature)}")
print(f"Variable: 'heart_rate'        | Value: {heart_rate:<15} | Type: {type(heart_rate)}")
print(f"Variable: 'body_weight'       | Value: {body_weight:<15} | Type: {type(body_weight)}")
print("-" * 50)