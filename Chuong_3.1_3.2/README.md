# HR Analytics – Descriptive & Diagnostic Analysis

## 1. Giới thiệu
Phân tích dữ liệu nhân sự (HR Analytics) nhằm tìm hiểu tình trạng nghỉ việc của nhân viên (Employee Attrition), xác định các nhóm nhân viên có tỷ lệ nghỉ việc cao và xem xét mối liên hệ giữa một số yếu tố nhân sự với tình trạng nghỉ việc.

**Dataset:** HR_Attrition_Enriched  
**Quy mô:** 1.470 nhân viên, 35 thuộc tính.

## 2. Phân tích mô tả (Descriptive Analysis)
Sử dụng Power BI để trực quan hóa dữ liệu, khám phá đặc điểm nhân sự và tình trạng nghỉ việc theo các khía cạnh:

- Tổng quan tình trạng nghỉ việc.
- Tỷ lệ nghỉ việc theo phòng ban (Department).
- Tỷ lệ nghỉ việc theo vị trí công việc (JobRole).
- Tỷ lệ nghỉ việc theo cấp bậc (JobLevel).
- Tỷ lệ nghỉ việc theo thâm niên (YearsAtCompany).
- Tỷ lệ nghỉ việc theo tình trạng làm thêm giờ (OverTime).

**Kết quả chính:** Tỷ lệ nghỉ việc chung là 16,12%. Các nhóm đáng chú ý gồm Sales Representative (39,76%), nhân viên có thâm niên 0–2 năm (29,82%) và JobLevel 1 (26,34%) và các nhân viên ở phòng ban Sales (20,63%).

## 3. Phân tích chẩn đoán (Diagnostic Analysis)
Sử dụng Excel để thực hiện các kiểm định thống kê nhằm đánh giá mối liên hệ giữa các yếu tố nhân sự và tình trạng nghỉ việc.

**Các phương pháp được sử dụng:**

- **Independent Two-Sample T-test (Welch's t-test):** So sánh Compa-Ratio trung bình giữa nhóm nhân viên nghỉ việc và nhóm nhân viên ở lại.
- **Chi-square Test of Independence:** Kiểm định mối liên hệ giữa OverTime và Attrition theo từng JobLevel.

**Kết quả chính:**
- Compa-Ratio: p-value = 0,1192 > 0,05. Chưa có đủ bằng chứng thống kê cho thấy Compa-Ratio trung bình khác biệt giữa hai nhóm nhân viên.
- OverTime và Attrition: Mối liên hệ có ý nghĩa thống kê tại JobLevel 1 và 2 (p-value < 0,05). Chưa ghi nhận ý nghĩa thống kê tại JobLevel 3, 4 và 5.

## 4. Công cụ sử dụng
- **Power BI:** Trực quan hóa và phân tích mô tả dữ liệu.
- **Microsoft Excel:** Xử lý dữ liệu, tính toán và thực hiện kiểm định thống kê.
