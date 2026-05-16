# Lead Scoring Skill - Kỹ năng Chấm điểm Khách hàng Tiềm năng (Bất động sản)

Kỹ năng này cho phép AI tự động phân tích nhu cầu khách hàng từ mô tả thô để xếp hạng mức độ tiềm năng, giúp đội ngũ kinh doanh ưu tiên xử lý các khách hàng chất lượng cao (VIP).

## 1. Thông tin Nguồn dữ liệu
- **Dữ liệu đầu vào**: Danh sách khách hàng từ Google Sheet [tại đây](https://docs.google.com/spreadsheets/d/1U3vT7Dnksm8NvPK_NW5BgzV9ohNK7tjJJvSAZUtP7vY/edit?usp=sharing).
- **Cột phân tích chính**: `nhu_cau_mo_ta` (Mô tả nhu cầu khách hàng).
- **Cấu trúc dữ liệu**: `id`, `ten_khach`, `sdt`, `nhu_cau_mo_ta`.

## 2. Tiêu chí Chấm điểm Chi tiết

### A. Nhóm VIP / Siêu tiềm năng (+50 điểm)
Cần nhận diện các từ khóa và ngữ cảnh sau:
- **Ngân sách lớn**: 
    - Có số tiền cụ thể từ 20 tỷ trở lên.
    - Các cụm từ: "tài chính mạnh", "không thành vấn đề", "ngân sách mở".
- **Loại hình cao cấp**: "Biệt thự đơn lập", "Penthouse", "Shophouse mặt đường lớn", "Quỹ đất công nghiệp", "Sàn văn phòng diện tích lớn".
- **Vị trí đắc địa**: "Quận 1", "Ven sông", "Vinhomes Ocean Park", "Phú Mỹ Hưng".
- **Đối tượng khách hàng**: "Chủ doanh nghiệp", "Nhà đầu tư chuyên nghiệp", "Mua sỉ", "Mua số lượng lớn".
- **Tính cấp thiết & Minh bạch**: "Pháp lý chuẩn 100%", "Sổ hồng riêng", "Muốn gặp trực tiếp chủ đầu tư để đàm phán".

### B. Nhóm Rác / Không tiềm năng (-50 điểm)
Cần nhận diện các dấu hiệu loại trừ:
- **Yêu cầu phi thực tế**: Giá thấp vô lý (VD: Nhà Quận 1 giá 1-2 tỷ, nhà trung tâm có sân vườn hồ bơi giá vài trăm triệu).
- **Không có nhu cầu**: "Nhầm số", "Không có nhu cầu", "Dữ liệu cũ", "Nhầm ngành".
- **Thiếu thiện chí**: "Hỏi giá cho vui", "Chưa có ý định mua", "Thái độ không hợp tác".
- **Spam / Quảng cáo**: Nội dung chứa "Bảo hiểm", "Vay vốn", "Mời chào dịch vụ".
- **Lỗi liên lạc**: "Thuê bao", "Gọi nhiều lần không bắt máy", "Không phản hồi Zalo".

### C. Nhóm Tiềm năng Trung bình (Giữ nguyên hoặc +10 điểm)
- Khách hàng tìm mua chung cư, nhà phố tầm trung (3-10 tỷ).
- Khách hàng cần vay ngân hàng, đang cân nhắc chính sách.
- Khách hàng có nhu cầu thực nhưng cần tư vấn thêm về pháp lý hoặc vị trí.

## 3. Quy trình Xử lý (Workflow)
1. **Trích xuất**: Đọc nội dung từ cột `nhu_cau_mo_ta` cho từng dòng khách hàng.
2. **Phân tích**: Sử dụng NLP để tìm kiếm từ khóa và hiểu ngữ cảnh theo bộ tiêu chí ở Mục 2.
3. **Phân loại**:
    - **Điểm >= 50**: Phân loại **"VIP"** (Chuyển ngay cho Best Seller).
    - **0 <= Điểm < 50**: Phân loại **"Tiềm năng"** (Chăm sóc theo quy trình chuẩn).
    - **Điểm < 0**: Phân loại **"Rác/Loại bỏ"** (Lưu trữ hoặc bỏ qua).

## 4. Ví dụ Minh họa
- **Input**: "Khách hàng là chủ doanh nghiệp, muốn mua 2 căn Shophouse mặt đường Vinhomes Ocean Park để đầu tư, tài chính không thành vấn đề."
- **Phân tích**: +50 (Chủ doanh nghiệp) +50 (Shophouse) +50 (Tài chính mạnh) -> **Điểm: 150**.
- **Kết quả**: **VIP**.

---
*Kỹ năng này được thiết lập dựa trên tài liệu `tieu_chi_cham_diem.txt` và dữ liệu thực tế từ hệ thống quản lý leads.*
