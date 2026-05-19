print("=== HỆ THỐNG SÀNG LỌC TIỀN PHẪU THUẬT ===")
print("Khoa Tim mạch - Bệnh viện Sức Khỏe Vàng\n")

try:
    age = int(input("Nhập số tuổi: "))
    blood_pressure = int(input("Nhập huyết áp tâm thu (mmHg): "))
    blood_sugar = int(input("Nhập đường huyết (mg/dL): "))
    
    print("-" * 40)

    if age < 0 or blood_pressure < 0 or blood_sugar < 0:
        print("[LỖI] Dữ liệu nhập vào không hợp lệ (Không được nhập số âm).")
        print("Vui lòng kiểm tra lại thiết bị đo hoặc thao tác nhập.")

    else:
        if age < 75:
            if blood_pressure >= 90 and blood_pressure <= 140:
                if blood_sugar < 150:
                    print(" KẾT QUẢ: ĐỦ ĐIỀU KIỆN PHẪU THUẬT.")
                else:
                    print(" KẾT QUẢ: TỪ CHỐI PHẪU THUẬT.")
                    print(f"Lý do: Đường huyết ({blood_sugar} mg/dL) vượt mức an toàn (< 150 mg/dL).")
            else:
                print(" KẾT QUẢ: TỪ CHỐI PHẪU THUẬT.")
                print(f"Lý do: Huyết áp ({blood_pressure} mmHg) không nằm trong giới hạn an toàn (90 - 140 mmHg).")
        else:
            print(" KẾT QUẢ: TỪ CHỐI PHẪU THUẬT.")
            print(f"Lý do: Tuổi của bệnh nhân ({age} tuổi) vượt quá ngưỡng an toàn phẫu thuật (< 75 tuổi).")

except ValueError:
    print("\n[LỖI] Dữ liệu nhập vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")

print("-" * 40)
print("Quy trình sàng lọc kết thúc.")
