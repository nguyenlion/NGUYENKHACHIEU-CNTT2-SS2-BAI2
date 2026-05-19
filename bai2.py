# code sau khi sửa
print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu đã được sửa lỗi
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    # Nêu rõ lý do cụ thể không đủ điều kiện
    if donor_age < 18 and donor_weight < 50:
        print("Reason: Underage (under 18) and underweight (under 50kg).")
    elif donor_age < 18:
        print("Reason: Underage (must be 18 or older).")
    else:
        print("Reason: Underweight (must be 50kg or heavier).")

# Toán tử logic đang bị dùng sai trong đoạn mã là or (ở dòng lệnh if donor_age >= 18 or donor_weight >= 50:). 
# Việc sử dụng or khiến hệ thống chấp nhận người hiến máu chỉ cần thỏa mãn một trong hai điều kiện, dẫn đến sai
# sót nghiêm trọng về mặt y tế.

# Thay thế toán tử or bằng and giúp khoá chặt luồng thực thi: chỉ những người vừa >= 18 tuổi vừa >= 50kg 
# mới được đi vào phòng hiến máu.Khối else lớn được chia nhỏ bằng các cấu trúc if-elif-else lồng nhau để 
# bắt chính xác lý do vi phạm (thiếu tuổi, thiếu cân hoặc thiếu cả hai), phục vụ tốt cho việc hiển thị thông tin minh bạch tới người dùng.

