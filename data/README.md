# HR Analytics – Chương 2: Thu thập và chuẩn bị dữ liệu kinh doanh

Repository này lưu trữ dữ liệu, tài liệu mô tả và các kết quả phân tích được sử dụng trong **Chương 2 – Thu thập và chuẩn bị dữ liệu kinh doanh** của đề tài HR Analytics về tình trạng nghỉ việc của nhân viên (Employee Attrition).

## 1. Nguồn dữ liệu

- **Tên bộ dữ liệu:** IBM HR Analytics Employee Attrition & Performance.
- **Nguồn tải:** Kaggle.
- **Quy mô dữ liệu gốc:** 1.470 bản ghi và 35 biến.
- **Đơn vị quan sát:** Mỗi dòng tương ứng với một nhân viên.
- **Thời gian quan sát:** Bộ dữ liệu không cung cấp khoảng thời gian quan sát cụ thể.

Bộ dữ liệu được sử dụng cho mục đích học tập và phân tích. Không diễn giải kết quả như số liệu vận hành hiện tại hoặc dữ liệu thực tế của một doanh nghiệp đang hoạt động.

## 2. Cấu trúc thư mục

```text
chuong2_data/
│
├── 01_raw_data/
│   └── WA_Fn-UseC_-HR-Employee-Attrition.csv.xlsx
│
├── 02_data_working/
│   └── HR_Attrition_Working.xlsx
│
├── 03_data_processed/
│   ├── HR_Attrition_Processed.xlsx
│   └── HR_Attrition_Enriched.xlsx
│
├── 04_documentation/
│   ├── Data_Dictionary.xlsx
│   ├── Data_Processing_Log.xlsx
│   └── Cost_Assumption_Log.xlsx
│
└── 05_analysis/
    ├── HR_Attrition_EDA.xlsx
    └── HR_Attrition_Sensitivity_Analysis.xlsx
```

## 3. Mô tả các thư mục và tệp

### `01_raw_data/` – Dữ liệu gốc

| Tệp | Nội dung |
|---|---|
| `WA_Fn-UseC_-HR-Employee-Attrition.csv.xlsx` | Bản dữ liệu gốc IBM HR Analytics được lưu dưới định dạng Excel để làm việc. |

Đây là nguồn dữ liệu ban đầu được tải trực tiếp từ Kaggle, mọi thao tác kiểm tra hoặc xử lý được thực hiện trên bản sao, không chỉnh sửa trực tiếp tệp này.

### `02_data_working/` – Dữ liệu làm việc

| Tệp | Nội dung |
|---|---|
| `HR_Attrition_Working.xlsx` | Bản sao dùng trong quá trình kiểm tra, profiling và chuẩn bị dữ liệu. |

### `03_data_processed/` – Dữ liệu sau xử lý và làm giàu

| Tệp | Nội dung |
|---|---|
| `HR_Attrition_Processed.xlsx` | Dữ liệu sau bước lựa chọn biến và kiểm tra/làm sạch. |
| `HR_Attrition_Enriched.xlsx` | Tập dữ liệu đã làm giàu, được dùng làm tập dữ liệu cho các bước phân tích tiếp theo. |

**`HR_Attrition_Enriched.xlsx` là tệp dữ liệu chính để các thành viên sử dụng ở các chương sau.**

Tệp này gồm hai sheet:

- `Data_Enriched`: 1.470 bản ghi, 35 cột, được tổ chức thành Excel Table `tbl_HR`.
- `Data_dictionary`: mô tả tên biến, kiểu dữ liệu và ý nghĩa của các biến trong tập dữ liệu đã làm giàu.

*Lưu ý*: Bộ dữ liệu ban đầu có 35 biến, sau xử lý bỏ bớt 3 biến còn 32 biến, thêm 3 biến bổ sung nên tổng cộng có 35 biến trong tập dữ liệu bàn giao.
Thông tin về ba biến bổ sung:

| Biến | Ý nghĩa |
|---|---|
| `RoleLevelMedianIncome` | Trung vị `MonthlyIncome` của nhóm nhân viên có cùng `JobRole` và `JobLevel`. |
| `CompaRatio` | Tỷ lệ `MonthlyIncome` của nhân viên so với `RoleLevelMedianIncome`. |
| `AnnualSalary` | Thu nhập năm quy đổi từ `MonthlyIncome × 12`. |

Công thức Compa-Ratio:

```text
CompaRatio = MonthlyIncome / RoleLevelMedianIncome
```

Compa-Ratio trong dự án được tính dựa trên trung vị nội bộ của nhóm `JobRole` và `JobLevel` trong chính bộ dữ liệu. Đây không phải dữ liệu benchmark lương thị trường bên ngoài.

### `04_documentation/` – Tài liệu mô tả và nhật ký

| Tệp | Nội dung |
|---|---|
| `Data_Dictionary.xlsx` | Từ điển mô tả các biến trong bộ dữ liệu gốc. |
| `Data_Processing_Log.xlsx` | Ghi nhận profiling, lựa chọn biến và các kết quả kiểm tra/làm sạch dữ liệu. |
| `Cost_Assumption_Log.xlsx` | Ghi nhận các tỷ lệ giả định dùng trong mô hình chi phí thay thế nhân viên. |

*Chú ý*: 
`Data_Dictionary.xlsx` là từ điển mô tả thông tin các biến trong BỘ DỮ LIỆU GỐC
`HR_Attrition_Enriched.xlsx` cũng có một sheet `Data_dictionary`, sheet này là thông tin các biến trong BỘ DỮ LIỆU BÀN GIAO (bộ dữ liệu để các thành viên sử dụng trong các bước sau), các thành viên chỉ cần sử dụng tệp `HR_Attrition_Enriched.xlsx` để làm việc, không cần xem các tệp khác để tránh bị rối.

### `05_analysis/` – Các tệp phân tích

| Tệp | Nội dung |
|---|---|
| `HR_Attrition_EDA.xlsx` | Các bảng thống kê tổng quan, phân tích Attrition, phân phối dữ liệu và phân tích ngoại lai. |
| `HR_Attrition_Sensitivity_Analysis.xlsx` | Các bảng tính hỗ trợ xây dựng trung vị thu nhập theo `JobRole`–`JobLevel` và phân tích độ nhạy chi phí thay thế theo ba kịch bản. |

Trong `HR_Attrition_Sensitivity_Analysis.xlsx`:

- `RoleLevel_Income`: tổng hợp số lượng nhân viên và trung vị thu nhập theo từng cặp `JobRole`–`JobLevel`.
- `Cost_Sensitivity`: tổng hợp kết quả ước tính chi phí theo ba kịch bản và biểu đồ so sánh.
- `Data_Enriched`: bản dữ liệu phục vụ các phép tính chi phí trong file phân tích.
- `README`: mô tả chức năng các sheet.

## 5. Tóm tắt quy trình chuẩn bị dữ liệu

1. **Dữ liệu gốc:** 1.470 bản ghi, 35 biến.
2. **Kiểm tra chất lượng:** rà soát kiểu dữ liệu, giá trị phân loại, miền giá trị, khóa định danh, bản ghi trùng và tính nhất quán giữa các biến liên quan.
3. **Lựa chọn biến:** loại khỏi tập dữ liệu phân tích ba biến hằng số `EmployeeCount`, `Over18`, `StandardHours`; giữ `EmployeeNumber` làm khóa định danh.
4. **Làm sạch:** không phát hiện giá trị thiếu hoặc bản ghi trùng hoàn toàn; không cần xóa bản ghi hay thay thế giá trị.
5. **Dữ liệu sau xử lý:** 1.470 bản ghi, 32 cột (gồm 31 biến phân tích và `EmployeeNumber`).
6. **Làm giàu dữ liệu:** bổ sung `RoleLevelMedianIncome`, `CompaRatio` và `AnnualSalary` vào tập dữ liệu bàn giao.

Việc loại ba biến hằng số là quyết định lựa chọn biến, không phải thao tác xóa bản ghi. Dữ liệu gốc được giữ riêng để phục vụ đối chiếu.

## 6. Giả định chi phí thay thế và phân tích độ nhạy

Bộ dữ liệu nguồn không cung cấp chi phí tuyển dụng, đào tạo hoặc thay thế nhân viên. Vì vậy, nhóm xây dựng mô hình mô phỏng dựa trên tỷ lệ phần trăm của `AnnualSalary`.

```text
EstimatedReplacementCost = AnnualSalary × ReplacementCostRate
```

Ba kịch bản giả định được sử dụng:

| Kịch bản | Tỷ lệ giả định |
|---|---:|
| Low | 25% |
| Base | 50% |
| High | 75% |

Chi phí thay thế chỉ được tính cho nhân viên có `Attrition = Yes`; các trường hợp còn lại được gán bằng 0 trong mô hình.

Các tỷ lệ 25%, 50% và 75% là **giả định do nhóm xây dựng để phân tích kịch bản**, không phải dữ liệu thực tế của IBM và không được khẳng định là tỷ lệ chuẩn ngành. Kết quả chỉ mang tính mô phỏng, không đại diện cho chi phí thay thế thực tế của doanh nghiệp.

## 7. Hướng dẫn sử dụng dữ liệu cho các chương tiếp theo

Nếu cần sử dụng dữ liệu đã chuẩn bị để tiếp tục phân tích:

1. Mở `03_data_processed/HR_Attrition_Enriched.xlsx`.
2. Sử dụng sheet `Data_Enriched` làm nguồn dữ liệu chính.
3. Tra cứu ý nghĩa và kiểu dữ liệu tại sheet `Data_dictionary`.
4. Giữ `EmployeeNumber` để đối chiếu bản ghi, nhưng không tự động xem đây là biến đầu vào cho mô hình.
5. Phân biệt các biến gốc với các biến dẫn xuất được bổ sung trong bước làm giàu dữ liệu.
6. Không sử dụng các tỷ lệ và chi phí giả định như dữ liệu thực tế. Khi cần tái sử dụng mô hình chi phí, tham khảo `Cost_Assumption_Log.xlsx` và `HR_Attrition_Sensitivity_Analysis.xlsx`.

## 8. Lưu ý và giới hạn dữ liệu

- Bộ dữ liệu không có mốc thời gian quan sát cụ thể; không tự suy diễn thành dữ liệu theo tháng, quý hoặc năm.
- Đơn vị tiền tệ của các biến thu nhập không được xác định trong phạm vi tài liệu dữ liệu đang sử dụng.
- Đơn vị của `DistanceFromHome` không được xác định trong phạm vi tài liệu dữ liệu đang sử dụng.
- `CompaRatio` phản ánh so sánh thu nhập nội bộ theo nhóm `JobRole` và `JobLevel`, không phải so sánh với thị trường lao động bên ngoài.
- Chi phí thay thế nhân viên là kết quả mô phỏng theo giả định, không phải chi phí thực tế.
