class QuanLyDiemHS:
    def __init__(self, ho_ten, lop, truong, diem_toan, diem_van, diem_anh):
        self.ho_ten = ho_ten
        self.lop = lop
        self.truong = truong
        self.diem_toan = diem_toan
        self.diem_van = diem_van
        self.diem_anh = diem_anh

    def diem_trung_binh(self):
        return (self.diem_toan + self.diem_van + self.diem_anh) / 3

    def __str__(self):
        return f"Họ tên: {self.ho_ten}, Lớp: {self.lop}, Trường: {self.truong}, Toán: {self.diem_toan}, Văn: {self.diem_van}, Anh: {self.diem_anh}, Trung bình: {self.diem_trung_binh():.2f}"


# Tạo danh sách ít nhất 3 học sinh
danh_sach_hs = [
    QuanLyDiemHS("Nguyễn Văn A", "9A", "THCS Hoa Sen", 9.5, 8.0, 7.5),
    QuanLyDiemHS("Trần Thị B", "9B", "THCS Hoa Sen", 8.5, 9.0, 9.5),
    QuanLyDiemHS("Lê Văn C", "9C", "THCS Hoa Sen", 9.5, 9.0, 9.5),
]

# Tìm học sinh có điểm trung bình cao nhất
max_diem_tb = max(hs.diem_trung_binh() for hs in danh_sach_hs)

# In thông tin các học sinh có điểm trung bình cao nhất
print("Học sinh có điểm trung bình cao nhất:")
for hs in danh_sach_hs:
    if abs(hs.diem_trung_binh() - max_diem_tb) < 1e-6:
        print(hs)
