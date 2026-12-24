from pathlib import Path
import json, textwrap

chapters = [
("Chương 1 — Database System Overview", [
("Trong ngữ cảnh hệ CSDL, metadata là gì?", ["Dữ liệu giao dịch mới nhất", "Dữ liệu mô tả cấu trúc và ràng buộc của CSDL", "Bản sao lưu của CSDL", "Kết quả truy vấn"], 1, "Metadata mô tả cấu trúc, kiểu dữ liệu, ràng buộc… và thường được lưu trong catalog của DBMS."),
("Đặc điểm nào KHÔNG phải đặc trưng của cách tiếp cận CSDL?", ["Tính tự mô tả", "Độc lập dữ liệu", "Mỗi ứng dụng tự quản lý các tệp riêng, không chia sẻ", "Hỗ trợ nhiều khung nhìn"], 2, "Cách tiếp cận CSDL nhấn mạnh chia sẻ dữ liệu và quản lý tập trung; các tệp riêng biệt là đặc trưng của file-based approach."),
("Data independence là khả năng nào?", ["Thay đổi lược đồ ở một mức mà ít ảnh hưởng mức cao hơn", "Mọi người dùng xem cùng một view", "Tự động mã hóa mọi dữ liệu", "Loại bỏ hoàn toàn metadata"], 0, "Độc lập dữ liệu giúp giảm phụ thuộc giữa chương trình và cách dữ liệu được lưu/biểu diễn.")
]),
("Chương 2A — ER Model", [
("Một entity type mô tả điều gì?", ["Một cá thể cụ thể", "Một tập hợp các thực thể cùng loại và có cùng thuộc tính", "Một phép kết nối bảng", "Một giá trị thuộc tính"], 1, "Entity type là mô tả chung; entity instance là một cá thể cụ thể."),
("Quan hệ 1:N giữa Department và Employee thường được hiểu thế nào?", ["Một nhân viên thuộc nhiều phòng ban", "Một phòng ban có thể có nhiều nhân viên; mỗi nhân viên thuộc một phòng ban", "Hai bên luôn có số lượng bằng nhau", "Không thể có thuộc tính quan hệ"], 1, "Cardinality ratio 1:N xác định phía 1 và phía N; cần đọc theo quy tắc nghiệp vụ."),
("Thuộc tính đa trị của một entity thường được ký hiệu thế nào trong ERD Chen?", ["Hình oval kép", "Hình chữ nhật kép", "Hình thoi kép", "Đường nối đôi"], 0, "Trong ký pháp Chen, multivalued attribute thường dùng oval kép.")
]),
("Chương 2B — EER Model", [
("Subclass kế thừa điều gì từ superclass?", ["Chỉ khóa chính", "Thuộc tính và các quan hệ có thể kế thừa", "Chỉ các thuộc tính đa trị", "Không kế thừa gì"], 1, "Inheritance cho phép subclass nhận thuộc tính và quan hệ của superclass."),
("Specialization disjoint có nghĩa gì?", ["Một superclass instance có thể thuộc nhiều subclass", "Một superclass instance chỉ thuộc tối đa một subclass trong tập specialization", "Mọi instance bắt buộc thuộc subclass", "Subclass không có khóa"], 1, "Disjoint loại trừ việc một instance đồng thời thuộc nhiều subclass trong cùng specialization."),
("Total specialization biểu thị điều gì?", ["Có superclass instance không thuộc subclass nào", "Mọi superclass instance phải thuộc ít nhất một subclass", "Mỗi subclass phải có hai khóa", "Các subclass phải rời nhau"], 1, "Total participation/covering constraint yêu cầu mọi instance của superclass thuộc ít nhất một subclass.")
]),
("Chương 3A — Relational Model & Mapping", [
("Trong mô hình quan hệ, tuple tương ứng với khái niệm nào trong bảng?", ["Cột", "Hàng", "Miền giá trị", "Lược đồ"], 1, "Tuple là một bộ/hàng; attribute là thuộc tính/cột."),
("Với quan hệ 1:N, khóa ngoại thường được đặt ở đâu khi ánh xạ ER sang quan hệ?", ["Phía 1", "Phía N", "Tạo bảng riêng cho mọi trường hợp", "Không cần khóa ngoại"], 1, "Đưa khóa chính của phía 1 sang phía N làm foreign key; thuộc tính quan hệ cũng thường đặt ở phía N."),
("Một quan hệ M:N được ánh xạ thế nào?", ["Đặt FK một phía vào phía kia", "Tạo quan hệ mới chứa khóa của hai thực thể làm FK", "Gộp hai thực thể thành một", "Bỏ quan hệ"], 1, "Quan hệ kết hợp thường dùng cặp FK; tổ hợp khóa có thể là PK nếu phù hợp ràng buộc.")
]),
("Chương 3B — Relational Algebra", [
("Phép chọn σ dùng để làm gì?", ["Chọn một số cột", "Lọc các bộ theo điều kiện", "Đổi tên quan hệ", "Kết hợp mọi cặp bộ"], 1, "Selection lọc hàng/bộ theo predicate."),
("Điều kiện để UNION hai quan hệ là gì?", ["Cùng tên bảng", "Tương thích hợp: cùng số thuộc tính và miền tương ứng tương thích", "Cùng số bộ", "Có cùng khóa chính"], 1, "Union compatibility yêu cầu cùng arity và kiểu/miền tương thích theo vị trí."),
("Phép chia ÷ thường phù hợp với truy vấn dạng nào?", ["Có ít nhất một", "Không tồn tại", "Với tất cả các giá trị trong một tập", "Sắp xếp giảm dần"], 2, "Division biểu diễn các truy vấn dạng 'for all' — thỏa với mọi phần tử của tập.")
]),
("Chương 4 — SQL & Advanced SQL", [
("Mệnh đề nào lọc nhóm sau GROUP BY?", ["WHERE", "HAVING", "ORDER BY", "DISTINCT"], 1, "WHERE lọc dòng trước khi nhóm; HAVING lọc nhóm sau GROUP BY."),
("Điều kiện nào kiểm tra giá trị NULL đúng cách?", ["col = NULL", "col <> NULL", "col IS NULL", "NULL = col"], 2, "SQL dùng IS NULL hoặc IS NOT NULL; so sánh thông thường với NULL cho kết quả UNKNOWN."),
("Muốn giữ cả dòng không khớp ở bảng trái thì dùng phép nối nào?", ["INNER JOIN", "LEFT OUTER JOIN", "CROSS JOIN", "SELF JOIN"], 1, "LEFT JOIN giữ mọi dòng bên trái; cột bên phải không khớp nhận NULL."),
]),
("Chương 5 — Functional Dependencies & Normalization", [
("X → Y có nghĩa gì?", ["Y xác định X", "X xác định duy nhất Y", "X và Y luôn là khóa", "X và Y không giao nhau"], 1, "Functional dependency X→Y nghĩa là các bộ có cùng X phải có cùng Y."),
("2NF loại bỏ loại phụ thuộc nào?", ["Phụ thuộc hàm", "Phụ thuộc bộ phận của thuộc tính không khóa vào một phần khóa ghép", "Mọi phụ thuộc bắc cầu", "Mọi khóa ghép"], 1, "2NF yêu cầu 1NF và không có non-prime attribute phụ thuộc bộ phận vào candidate key."),
("Điều kiện BCNF là gì?", ["Mọi determinant là siêu khóa", "Mọi thuộc tính đều là khóa", "Không có khóa ngoại", "Không có khóa ghép"], 0, "Với mọi FD không tầm thường X→Y, X phải là superkey.")
]),
("Chương 6 — Storage & Indexing", [
("Chỉ mục dense khác sparse ở điểm nào?", ["Dense có entry cho mọi giá trị khóa/tìm kiếm hoặc bản ghi; sparse chỉ có entry chọn lọc", "Dense không cần khóa", "Sparse luôn nhanh hơn", "Dense chỉ dùng cho hash"], 0, "Dense index có mật độ entry cao hơn; sparse index thường dựa trên file có thứ tự và cần ít entry hơn."),
("B+-Tree thường lưu dữ liệu bản ghi hoặc con trỏ bản ghi ở đâu?", ["Chỉ ở nút gốc", "Ở các nút lá", "Chỉ ở nút trong", "Không lưu con trỏ"], 1, "B+-Tree giữ các entry dữ liệu ở lá; nút trong chủ yếu điều hướng và các lá thường liên kết."),
("Hash file organization phù hợp nhất với kiểu truy vấn nào?", ["Range query", "Equality search theo khóa băm", "ORDER BY", "Prefix search"], 1, "Hashing hiệu quả cho tra cứu bằng, không tự nhiên hỗ trợ truy vấn khoảng.")
]),
("Chương 7 — Database Security", [
("Bộ ba CIA gồm những thuộc tính nào?", ["Confidentiality, Integrity, Availability", "Control, Identity, Access", "Create, Insert, Alter", "Cipher, Index, Audit"], 0, "CIA là bí mật, toàn vẹn và sẵn sàng."),
("RBAC cấp quyền chủ yếu dựa trên yếu tố nào?", ["Địa chỉ IP", "Vai trò của người dùng", "Tên máy tính", "Kích thước bảng"], 1, "Role-Based Access Control gán quyền cho role rồi gán người dùng vào role."),
("Mã hóa bất đối xứng sử dụng gì?", ["Một khóa duy nhất cho cả hai chiều", "Một cặp khóa công khai và bí mật", "Không cần khóa", "Chỉ dùng mật khẩu dạng rõ"], 1, "Public-key cryptography dùng key pair; khóa công khai có thể chia sẻ, khóa riêng cần bảo vệ.")
])
]

# Build 50-question mock exam, preserving exam topic proportions.
exam = []
for ci, (chapter, qs) in enumerate(chapters):
    for q in qs:
        exam.append({"chapter": chapter, "q": q[0], "opts": q[1], "a": q[2], "exp": q[3]})
# Add 29 applied/conceptual exam items to reach 50, weighted toward SQL, ERD, mapping, security, normalization.
extra = [
("Chương 1","Trong kiến trúc ba lược đồ, lược đồ ngoài mô tả:",["Cách lưu file vật lý","Khung nhìn của nhóm người dùng/ứng dụng","Toàn bộ cấu trúc logic chung","Các sector trên đĩa"],1,"External schema mô tả view phù hợp với nhóm người dùng."),
("Chương 1","Thay đổi cách tổ chức file trên đĩa mà không đổi lược đồ khái niệm là ví dụ của:",["Physical data independence","Logical data independence","Entity integrity","Referential integrity"],0,"Độc lập dữ liệu vật lý là thay đổi internal schema mà không ảnh hưởng conceptual schema."),
("Chương 2A","Thực thể yếu thường được nhận diện bởi:",["Khóa riêng đầy đủ độc lập","Partial key và identifying relationship với owner","Không có thuộc tính","Quan hệ M:N bắt buộc"],1,"Weak entity phụ thuộc owner; partial key kết hợp khóa owner để định danh."),
("Chương 2A","Nếu mọi sinh viên phải thuộc đúng một lớp, participation của STUDENT trong relationship BELONGS_TO là:",["Partial","Total","Không xác định","Multivalued"],1,"Mọi sinh viên đều tham gia quan hệ nên total participation."),
("Chương 2A","Quan hệ giữa EMPLOYEE và chính EMPLOYEE được gọi là:",["Binary unrelated","Recursive/unary relationship","Ternary relationship","Weak entity"],1,"Recursive relationship là quan hệ giữa các thực thể cùng một entity type."),
("Chương 2A","Thuộc tính AGE được tính từ DATE_OF_BIRTH là:",["Key attribute","Derived attribute","Multivalued attribute","Composite key"],1,"AGE có thể suy ra từ ngày sinh nên là derived attribute."),
("Chương 2A","Một relationship có degree 3 nối ba entity type là:",["Unary","Binary","Ternary","Recursive"],2,"Degree là số entity type tham gia; ba loại là ternary."),
("Chương 2B","Specialization overlapping cho phép:",["Một instance thuộc nhiều subclass","Mỗi instance chỉ thuộc một subclass","Không có subclass","Subclass không kế thừa"],0,"Overlapping cho phép một superclass instance thuộc nhiều subclass."),
("Chương 2B","Partial specialization nghĩa là:",["Mọi superclass instance phải thuộc subclass","Có thể tồn tại superclass instance không thuộc subclass nào","Subclass không có thuộc tính riêng","Các subclass bắt buộc disjoint"],1,"Partial không yêu cầu mọi superclass instance thuộc một subclass."),
("Chương 2B","Category/union type là:",["Một subclass của một superclass duy nhất","Một subclass được hình thành từ hợp của nhiều superclass khác nhau","Một thuộc tính đa trị","Một khóa ngoại"],1,"Category/union subclass có thể có superclass thuộc các entity type khác nhau."),
("Chương 3A","R(A,B,C) có 5 tuple và 3 thuộc tính. Cardinality và degree lần lượt là:",["3 và 5","5 và 3","5 và 5","3 và 3"],1,"Cardinality là số tuple (5), degree là số thuộc tính (3)."),
("Chương 3A","Ràng buộc entity integrity yêu cầu:",["FK luôn khác NULL","PK không được NULL","Mọi thuộc tính đều UNIQUE","Mọi bảng phải có hai khóa"],1,"Primary key phải duy nhất và không NULL."),
("Chương 3A","FK trong bảng CHILD tham chiếu PK PARENT. Giá trị FK không NULL phải:",["Luôn lớn hơn 0","Khớp một giá trị khóa được tham chiếu","Khác mọi giá trị PK","Là chuỗi"],1,"Referential integrity yêu cầu FK khớp khóa được tham chiếu, trừ khi NULL được phép."),
("Chương 3A","Ánh xạ thuộc tính đa trị PHONE của PERSON thường tạo:",["Một cột PHONE lặp nhiều giá trị","Quan hệ PERSON_PHONE chứa khóa PERSON và PHONE","Một subclass PHONE","Một trigger"],1,"Multivalued attribute được tách thành relation riêng, có FK tới owner."),
("Chương 3A","Trong ánh xạ weak entity, PK thường gồm:",["Chỉ partial key","PK owner kết hợp partial key","Chỉ PK owner","Một thuộc tính ngẫu nhiên"],1,"Owner key + partial key định danh weak entity."),
("Chương 3A","Quan hệ 1:1 thường đặt FK ở phía:",["Có total participation, nếu thuận tiện","Luôn phía có tên alphabet trước","Luôn phía có ít thuộc tính","Không bao giờ đặt FK"],0,"Đặt FK phía total participation giúp hạn chế NULL; có thể chọn theo ràng buộc thiết kế."),
("Chương 3B","Phép chiếu π loại bỏ điều gì theo ngữ nghĩa tập hợp?",["Các cột không chọn và bộ trùng","Các dòng thỏa điều kiện","Các quan hệ rỗng","Các khóa ngoại"],0,"Projection chọn thuộc tính và loại trùng theo relational algebra set semantics."),
("Chương 3B","Natural join kết hợp các bộ dựa trên:",["Mọi cặp bộ","Các thuộc tính cùng tên với điều kiện bằng nhau","Chỉ khóa chính","Điều kiện lớn hơn"],1,"Natural join tự nối bằng các thuộc tính cùng tên và thường loại cột trùng sau nối."),
("Chương 4","Lệnh nào tạo cấu trúc bảng?",["INSERT","CREATE TABLE","UPDATE","SELECT"],1,"CREATE TABLE thuộc DDL."),
("Chương 4","Lệnh nào thêm dữ liệu mới vào bảng?",["INSERT","ALTER","DROP","GRANT"],0,"INSERT thêm các hàng."),
("Chương 4","Muốn lấy tên phòng ban và số nhân viên, cần nhóm theo phòng ban và đếm nhân viên. Hàm phù hợp:",["SUM(*)","COUNT(*)","AVG(*)","MIN(*)"],1,"COUNT(*) đếm số hàng trong mỗi nhóm."),
("Chương 4","Điều kiện lọc bản ghi trước khi GROUP BY là:",["HAVING","WHERE","ORDER BY","UNION"],1,"WHERE lọc các hàng trước bước nhóm."),
("Chương 4","Subquery trả về nhiều giá trị thường kết hợp với toán tử:",["= đơn lẻ luôn luôn","IN","IS NULL","LIKE"],1,"IN kiểm tra giá trị có thuộc tập kết quả của subquery hay không."),
("Chương 4","Trong trigger SQL Server, bảng logic INSERTED chứa:",["Các hàng mới được thêm/cập nhật","Các hàng cũ bị xóa/cập nhật","Danh sách user","Schema của bảng"],0,"INSERTED chứa phiên bản mới; DELETED chứa phiên bản cũ trong ngữ cảnh trigger DML."),
("Chương 4","Stored procedure khác function ở điểm thường gặp nào?",["Procedure không thể nhận tham số","Function thường phải trả về giá trị; procedure có thể thực hiện tác vụ và trả result/status","Function luôn tự chạy khi INSERT","Procedure chỉ dùng trong SELECT"],1,"Đây là khác biệt khái quát; chi tiết phụ thuộc hệ quản trị CSDL."),
("Chương 5","Nếu X+ chứa mọi thuộc tính của R thì X là:",["Không phải superkey","Superkey","Chắc chắn candidate key","Một foreign key"],1,"X+ = toàn bộ thuộc tính nghĩa là X là superkey; tối thiểu mới là candidate key."),
("Chương 5","Một candidate key là:",["Superkey tối thiểu","Bất kỳ tập thuộc tính nào","Luôn chỉ có một thuộc tính","Thuộc tính không prime"],0,"Candidate key là superkey không có tập con thực sự nào vẫn là superkey."),
("Chương 5","Phân rã lossless đảm bảo:",["Không thể join lại","Join các quan hệ con tái tạo đúng quan hệ ban đầu, không sinh bộ giả","Mọi FD đều được bảo toàn","Không cần khóa"],1,"Lossless join tránh spurious tuples khi tái kết hợp."),
("Chương 6","Index thường giúp:",["Tăng tốc truy xuất nhưng có chi phí lưu trữ/cập nhật","Loại bỏ mọi nhu cầu backup","Đảm bảo không có deadlock","Tự mã hóa dữ liệu"],0,"Index tăng tốc tìm kiếm nhưng tốn dung lượng và làm tăng chi phí cập nhật."),
("Chương 6","B+-Tree có lợi cho range query vì:",["Không cần thứ tự khóa","Các lá có thứ tự và thường liên kết tuần tự","Chỉ hỗ trợ equality","Mọi khóa nằm ở root"],1,"Các lá liên kết hỗ trợ duyệt khoảng khóa hiệu quả."),
("Chương 7","DAC cho phép quyết định quyền truy cập chủ yếu dựa trên:",["Chủ sở hữu đối tượng có thể cấp quyền","Nhãn bảo mật bắt buộc","Vai trò công việc duy nhất","Vị trí vật lý ổ đĩa"],0,"Discretionary Access Control dựa vào quyền của owner và việc ủy quyền."),
("Chương 7","MAC khác DAC ở điểm nổi bật nào?",["Người dùng tự do đổi mọi quyền","Chính sách dựa trên nhãn/mức phân loại và quy tắc tập trung","Không có xác thực","Chỉ dùng mật khẩu"],1,"Mandatory Access Control áp dụng chính sách tập trung dựa trên security labels/clearance."),
("Chương 7","Mục tiêu của integrity trong CIA là:",["Dữ liệu luôn công khai","Ngăn sửa đổi trái phép và bảo đảm tính chính xác","Dịch vụ luôn trực tuyến","Ẩn danh người dùng"],1,"Integrity bảo vệ tính đúng đắn và chống sửa đổi trái phép."),
("Chương 7","Chứng chỉ số thường được CA dùng để:",["Liên kết danh tính với public key","Lưu mật khẩu dạng rõ","Tạo khóa ngoại","Tăng tốc truy vấn"],0,"CA ký chứng chỉ để xác nhận mối liên hệ giữa danh tính và public key.")
]
for item in extra:
    exam.append({"chapter":item[0],"q":item[1],"opts":item[2],"a":item[3],"exp":item[4]})
assert len(exam)==50, len(exam)

exercises = [
("Ch1","Phân biệt data, information, knowledge, wisdom bằng một ví dụ quản lý thư viện; giải thích vì sao DBMS catalog chứa metadata.","Bài làm cần chỉ ra dữ kiện thô, kết quả xử lý, hiểu biết rút ra, quyết định; metadata mô tả cấu trúc/ràng buộc."),
("Ch1","Một trường lưu sinh viên bằng nhiều file Excel riêng của từng phòng. Nêu ít nhất 4 vấn đề của file-based approach và cách DBMS giảm chúng.","Gợi ý: redundancy, inconsistency, isolation, program-data dependence, concurrency, security/backup."),
("Ch1","Giải thích external, conceptual, internal schema và nêu ví dụ về physical data independence.","Phân biệt view người dùng, cấu trúc logic tổng thể, cách lưu vật lý; đổi index/file organization mà không đổi conceptual schema."),
("Ch2A","Thiết kế ERD cho thư viện: BOOK, COPY, MEMBER, LOAN. Xác định thuộc tính, khóa, quan hệ, cardinality và participation; mô tả quy tắc mượn.","Cần phân biệt BOOK với từng COPY; LOAN ghi nhận lần mượn, ngày mượn/ngày trả; nêu rõ cardinality theo nghiệp vụ."),
("Ch2A","Mô hình hóa EMPLOYEE quản lý EMPLOYEE. Xác định recursive relationship, role names, cardinality và participation.","Dùng quan hệ MANAGES với hai role supervisor/subordinate; xác định một quản lý có thể quản lý nhiều nhân viên."),
("Ch2A","Một PERSON có nhiều số điện thoại và địa chỉ gồm số nhà, đường, quận. Phân loại thuộc tính và đề xuất ERD.","PHONE là multivalued; ADDRESS có thể composite; chọn key định danh PERSON."),
("Ch2B","Thiết kế EER cho PERSON được chuyên biệt thành STUDENT và EMPLOYEE. Đề xuất disjoint/overlapping, total/partial theo hai quy tắc nghiệp vụ khác nhau.","Nêu rõ constraint phụ thuộc nghiệp vụ: một người có thể đồng thời học và làm; có thể có người không thuộc hai nhóm."),
("Ch2B","Mô hình VEHICLE có CAR và TRUCK. Giải thích superclass/subclass, thuộc tính kế thừa và một specialization hierarchy phù hợp.","Thuộc tính chung ở VEHICLE; thuộc tính riêng ở CAR/TRUCK; xác định disjoint/total nếu đề bài yêu cầu."),
("Ch2B","Một OWNER có thể là PERSON hoặc COMPANY; mô hình hóa PROPERTY thuộc sở hữu bởi một OWNER. Giải thích category/union type.","OWNER là category từ PERSON ∪ COMPANY; PROPERTY liên kết OWNER; nêu cách định danh/khóa phù hợp."),
("Ch3A","Cho DEPARTMENT(DeptID, Name) và EMPLOYEE(EmpID, Name, DeptID). Xác định PK, FK và các ràng buộc toàn vẹn.","DeptID là PK DEPARTMENT và FK ở EMPLOYEE; EmpID là PK; thảo luận NULL theo participation."),
("Ch3A","Ánh xạ ER gồm CUSTOMER 1:N ORDER, ORDER M:N PRODUCT (có Quantity), và CUSTOMER có nhiều Email. Viết lược đồ quan hệ và PK/FK.","ORDER chứa CustomerID FK; ORDER_PRODUCT chứa OrderID, ProductID, Quantity; CUSTOMER_EMAIL chứa CustomerID, Email."),
("Ch3A","Một weak entity DEPENDENT phụ thuộc EMPLOYEE, partial key DepName. Viết quan hệ sau mapping.","DEPENDENT(EmpID, DepName, …), PK(EmpID, DepName), EmpID FK tới EMPLOYEE."),
("Ch3B","Cho STUDENT(Sid, Major), ENROLL(Sid, Cid), COURSE(Cid, Title). Viết biểu thức đại số quan hệ tìm sinh viên đã đăng ký course có Cid='DB01'.","Có thể dùng σ_{Cid='DB01'}(ENROLL) rồi join STUDENT; cuối cùng π các thuộc tính cần trả."),
("Ch3B","Viết biểu thức tìm các mã sinh viên đăng ký tất cả môn học trong REQUIRED(Cid), dùng phép chia.","π_{Sid,Cid}(ENROLL) ÷ π_{Cid}(REQUIRED)."),
("Ch3B","Giải thích khác nhau giữa selection, projection, theta join và natural join bằng ví dụ ngắn.","Selection lọc hàng; projection chọn cột; theta join theo điều kiện; natural join tự ghép thuộc tính cùng tên."),
("Ch4","Viết SQL tạo STUDENT(Sid PK, FullName NOT NULL, Email UNIQUE, DeptID FK) và thêm hai bản ghi mẫu.","Dùng CREATE TABLE với PRIMARY KEY, NOT NULL, UNIQUE, FOREIGN KEY; INSERT với danh sách cột rõ ràng."),
("Ch4","Cho EMPLOYEE(EmpID, Name, DeptID, Salary). Viết truy vấn tính số nhân viên và lương trung bình từng phòng ban, chỉ hiện phòng có từ 5 nhân viên.","GROUP BY DeptID; COUNT(*), AVG(Salary); HAVING COUNT(*) >= 5."),
("Ch4","Viết truy vấn tìm nhân viên có lương lớn hơn lương trung bình toàn công ty; sau đó giải thích cách hoạt động của subquery.","So sánh Salary với scalar subquery SELECT AVG(Salary) FROM EMPLOYEE."),
("Ch5","Cho R(A,B,C,D), F={A→B, B→C, AC→D}. Tính A+ và xác định A có phải superkey không.","A+ = {A,B,C}; không có D nên A không là superkey."),
("Ch5","Cho R(A,B,C), F={A→B, B→C}. Xác định khóa ứng viên và phân tích vi phạm 3NF/BCNF.","A+={A,B,C}; A là candidate key. B→C có determinant không là superkey và C non-prime, vi phạm 3NF/BCNF."),
("Ch5","Cho R(StudentID, CourseID, StudentName, CourseName, Grade), khóa ghép (StudentID,CourseID). Chỉ ra phụ thuộc bộ phận và đề xuất phân rã 2NF.","StudentID→StudentName; CourseID→CourseName; tách STUDENT, COURSE, ENROLL(StudentID,CourseID,Grade)."),
("Ch6","So sánh heap/unordered, ordered và hash file organization; chọn kiểu phù hợp cho equality lookup và range scan.","Hash cho equality; ordered/B+-Tree phù hợp range; heap thuận tiện insert đơn giản nhưng tìm kiếm thường phải scan."),
("Ch6","Giải thích dense vs sparse index và vì sao sparse index thường cần file có thứ tự.","Dense có entry dày hơn; sparse chỉ có entry đại diện, cần dựa vào thứ tự để tìm vùng dữ liệu."),
("Ch6","Mô tả cấu trúc B+-Tree và lý do nó hỗ trợ truy vấn theo khoảng.","Nút trong điều hướng, lá chứa entry dữ liệu/con trỏ; lá liên kết theo thứ tự."),
("Ch7","Phân biệt authentication, authorization và auditing bằng ví dụ hệ thống quản lý điểm.","Authentication xác minh danh tính; authorization quyết định quyền; auditing ghi lại hoạt động."),
("Ch7","Thiết kế ma trận quyền đơn giản cho Student, Lecturer, Registrar đối với STUDENT, COURSE, GRADE.","Áp dụng least privilege; sinh viên chỉ xem điểm của mình; giảng viên cập nhật điểm lớp phụ trách; registrar quản lý hồ sơ."),
("Ch7","So sánh DAC, MAC và RBAC; chọn mô hình phù hợp cho trường đại học và giải thích.","RBAC thường dễ quản trị theo vai trò; DAC linh hoạt theo owner; MAC phù hợp môi trường nhãn phân loại nghiêm ngặt.")
]
assert len(exercises)==27

html = r'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Database HK261 — Bộ ôn tập</title>
<style>
:root{--bg:#f5f7fb;--card:#fff;--ink:#172033;--muted:#657087;--line:#dfe5ef;--accent:#315fce;--good:#137a48;--bad:#b42318}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,Segoe UI,sans-serif}
header{background:#172b4d;color:white;padding:28px 18px}header .wrap,main{max-width:1050px;margin:auto}h1{margin:0 0 8px;font-size:clamp(24px,4vw,36px)}header p{margin:4px 0;color:#e2e9f6}
main{padding:20px 14px 60px}.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}.tab,button{border:0;border-radius:10px;padding:10px 14px;background:#e5ebf7;color:#18315d;font-weight:650;cursor:pointer}.tab.active,button.primary{background:var(--accent);color:white}
.panel,.question,.exercise{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:17px;margin:12px 0;box-shadow:0 2px 10px #14213d08}
h2{font-size:22px;margin:8px 0}h3{font-size:17px;margin:4px 0 10px}.muted{color:var(--muted);font-size:14px}.option{display:flex;gap:10px;padding:8px 10px;margin:6px 0;border:1px solid var(--line);border-radius:9px;cursor:pointer}.option:has(input:checked){border-color:var(--accent);background:#f0f4ff}.option input{margin-top:5px}
.feedback{padding:10px 12px;border-radius:9px;margin-top:10px;background:#f2f5fa}.correct{color:var(--good);font-weight:700}.wrong{color:var(--bad);font-weight:700}
.hidden{display:none!important}.bar{height:9px;background:#e7ebf3;border-radius:10px;overflow:hidden}.bar>i{display:block;height:100%;background:var(--accent);width:0}.timer{font-size:22px;font-weight:800;font-variant-numeric:tabular-nums}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}.tag{display:inline-block;background:#eef2fa;border-radius:30px;padding:3px 9px;font-size:12px;color:#43516b}
textarea{width:100%;min-height:90px;border:1px solid var(--line);border-radius:9px;padding:10px;font:inherit}.actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
@media print{header,.tabs,button{display:none!important}body{background:white}.panel,.question,.exercise{box-shadow:none;break-inside:avoid}}
</style></head><body>
<header><div class="wrap"><h1>Database Systems — Bộ ôn tập HK261</h1>
<p>Quiz 7 chương · 27 bài tập vận dụng · Đề thi thử 50 câu / 90 phút</p>
<p class="muted" style="color:#d7e2f4">Bám theo bộ slide Chương 1–7 và file cấu trúc đề thi bạn đã cung cấp.</p></div></header>
<main>
<div class="tabs">
<button class="tab active" data-tab="quiz">Quiz lý thuyết</button>
<button class="tab" data-tab="practice">Bài tập vận dụng</button>
<button class="tab" data-tab="exam">Đề thi thử HK261</button>
</div>
<section id="quiz" class="panel">
<h2>Quiz lý thuyết từng chương</h2><p class="muted">Mỗi chương có 3 câu, mỗi câu chỉ có một đáp án đúng. Chọn đáp án rồi bấm “Chấm quiz” để xem giải thích.</p>
<div id="quizArea"></div><div class="actions"><button class="primary" id="gradeQuiz">Chấm quiz</button><button id="resetQuiz">Làm lại quiz</button></div><div id="quizScore"></div>
</section>
<section id="practice" class="hidden">
<div class="panel"><h2>27 bài tập vận dụng</h2><p class="muted">Mỗi chương có ít nhất 3 bài, tăng dần từ nhận biết/giải thích đến thiết kế và phân tích. Gợi ý đáp án ngắn được ẩn; hãy tự làm trước rồi mở phần gợi ý.</p>
<div id="exerciseArea"></div></div></section>
<section id="exam" class="hidden">
<div class="panel"><h2>Đề thi thử HK261</h2><div class="grid"><div><span class="muted">Số câu</span><h3>50 câu trắc nghiệm</h3></div><div><span class="muted">Thời gian</span><h3>90 phút</h3></div><div><span class="muted">Cách tính</span><h3>2 điểm/câu</h3></div></div>
<p class="muted">Đồng hồ bắt đầu khi bấm “Bắt đầu”. Bài làm chỉ được chấm và hiện đáp án sau khi nộp. Nếu hết giờ, hệ thống tự khóa và chấm bài.</p>
<div class="actions"><button class="primary" id="startExam">Bắt đầu làm bài</button><span class="timer" id="timer">90:00</span><span class="tag" id="examProgress">Chưa bắt đầu</span></div>
<div class="bar"><i id="progressBar"></i></div></div>
<div id="examArea"></div>
<div class="panel hidden" id="submitPanel"><button class="primary" id="submitExam">Nộp bài và xem kết quả</button></div>
<div id="examResult"></div>
</section>
</main>
<script>
const chapters = __CHAPTERS__;
const exam = __EXAM__;
const exercises = __EXERCISES__;
const $=s=>document.querySelector(s);
document.querySelectorAll('.tab').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.tab').forEach(x=>x.classList.toggle('active',x===b));['quiz','practice','exam'].forEach(id=>$('#'+id).classList.toggle('hidden',id!==b.dataset.tab));}));
function escapeHtml(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function renderQuiz(){
 let n=0,html='';
 chapters.forEach((ch,ci)=>{html+=`<h3>${escapeHtml(ch[0])}</h3>`;ch[1].forEach((q,qi)=>{let id=`q${ci}_${qi}`;html+=`<div class="question" data-qid="${id}"><b>${++n}. ${escapeHtml(q[0])}</b>${q[1].map((o,i)=>`<label class="option"><input type="radio" name="${id}" value="${i}"><span>${'ABCD'[i]}. ${escapeHtml(o)}</span></label>`).join('')}<div class="feedback hidden" id="f_${id}"></div></div>`})});
 $('#quizArea').innerHTML=html;
}
renderQuiz();
$('#gradeQuiz').onclick=()=>{let total=0,correct=0;chapters.forEach((ch,ci)=>ch[1].forEach((q,qi)=>{total++;let id=`q${ci}_${qi}`,v=document.querySelector(`input[name="${id}"]:checked`),f=$('#f_'+id);f.classList.remove('hidden');if(v&&+v.value===q[2]){correct++;f.innerHTML=`<span class="correct">Đúng.</span> ${escapeHtml(q[3])}`}else{f.innerHTML=`<span class="wrong">Chưa đúng. Đáp án: ${'ABCD'[q[2]]}.</span> ${escapeHtml(q[3])}`}}));$('#quizScore').innerHTML=`<h3>Kết quả: ${correct}/${total} câu (${Math.round(correct/total*100)}%)</h3>`;};
$('#resetQuiz').onclick=()=>{renderQuiz();$('#quizScore').innerHTML='';};
$('#exerciseArea').innerHTML=exercises.map((e,i)=>`<article class="exercise"><span class="tag">${escapeHtml(e[0])}</span><h3>Bài ${i+1}. ${escapeHtml(e[1])}</h3><textarea placeholder="Viết lời giải của bạn tại đây…"></textarea><details><summary>Xem gợi ý / tiêu chí tự kiểm tra</summary><p>${escapeHtml(e[2])}</p></details></article>`).join('');
let started=false,submitted=false,remaining=5400,clock=null;
function renderExam(){ $('#examArea').innerHTML=exam.map((q,i)=>`<div class="question"><span class="tag">${escapeHtml(q.chapter)}</span><b style="display:block;margin:7px 0">${i+1}. ${escapeHtml(q.q)}</b>${q.opts.map((o,j)=>`<label class="option"><input type="radio" name="e${i}" value="${j}" ${!started||submitted?'disabled':''}><span>${'ABCD'[j]}. ${escapeHtml(o)}</span></label>`).join('')}<div class="feedback hidden" id="ef${i}"></div></div>`).join('');}
renderExam();
function updateProgress(){let n=exam.filter((q,i)=>document.querySelector(`input[name="e${i}"]:checked`)).length;$('#examProgress').textContent=`Đã chọn ${n}/50`;$('#progressBar').style.width=(n/50*100)+'%';}
$('#examArea').addEventListener('change',updateProgress);
function tick(){let m=Math.floor(remaining/60),s=remaining%60;$('#timer').textContent=String(m).padStart(2,'0')+':'+String(s).padStart(2,'0');if(remaining<=0){clearInterval(clock);finishExam(true);return;}remaining--;}
$('#startExam').onclick=()=>{if(started)return;started=true;$('#startExam').disabled=true;$('#submitPanel').classList.remove('hidden');renderExam();updateProgress();tick();clock=setInterval(tick,1000);};
$('#submitExam').onclick=()=>finishExam(false);
function finishExam(auto){if(submitted||!started)return;submitted=true;clearInterval(clock);let score=0,answered=0;exam.forEach((q,i)=>{let v=document.querySelector(`input[name="e${i}"]:checked`),f=$('#ef'+i);if(v)answered++;if(v&&+v.value===q.a)score++;document.querySelectorAll(`input[name="e${i}"]`).forEach(x=>x.disabled=true);f.classList.remove('hidden');let chosen=v?String.fromCharCode(65+(+v.value)):'Bỏ trống';f.innerHTML=`<b class="${v&&+v.value===q.a?'correct':'wrong'}">${v&&+v.value===q.a?'Đúng':'Sai / bỏ trống'} — Bạn chọn ${chosen}; đáp án ${'ABCD'[q.a]}.</b><br>${escapeHtml(q.exp)}`;});$('#submitPanel').classList.add('hidden');$('#examResult').innerHTML=`<div class="panel"><h2>Kết quả ${auto?'(hết giờ — tự động nộp)':'(đã nộp bài)'}</h2><h1>${score}/50 câu đúng</h1><h3>${(score*0.2).toFixed(1)}/10 điểm</h3><p>Đã trả lời ${answered}/50 câu. Đáp án và giải thích đã được mở sau khi nộp.</p><button onclick="window.print()">In kết quả</button></div>`;$('#examProgress').textContent='Đã nộp bài';}
</script></body></html>'''
html = html.replace("__CHAPTERS__", json.dumps(chapters, ensure_ascii=False))
html = html.replace("__EXAM__", json.dumps(exam, ensure_ascii=False))
html = html.replace("__EXERCISES__", json.dumps(exercises, ensure_ascii=False))
out = Path("/mnt/data/Database_HK261_Bo_On_Tap.html")
out.write_text(html, encoding="utf-8")
print(f"Đã tạo bộ ôn tập: {out.name}")
print(f"Quiz: {sum(len(c[1]) for c in chapters)} câu | Bài tập: {len(exercises)} | Đề thi: {len(exam)} câu")
