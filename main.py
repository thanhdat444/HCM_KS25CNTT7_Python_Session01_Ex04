patient_id = input("Mời nhập mã bệnh nhân: ");
body_temperature = float(input("Mời bạn nhập nhiệt độ cơ thể: "));
heart_rate = int(input("Mời bạn nhập nhịp tim vào: "));

print("--- KẾT QUẢ CHUAANR HÓA DỮ LIỆU ---");
print("Mã bệnh nhân:", patient_id);
print("Nhiệt độ cơ thể", body_temperature, "độ C");
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(body_temperature));
print("Nhịp tim:", heart_rate, "nhịp/phút");
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate));
print("--------------------------------");
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!");