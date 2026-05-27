# input số lượng chi nhánh số học viên mỗi lớp
# luông logic nếu số học viên = 0: bỏ qua đánh giá, nếu 0<số học viên<20:lớp cần nhắc nhở,nếu >= 20 lớp học ổn định

num_branches = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, num_branches + 1):
    print(f"\nChi nhánh {branch}:")
    for classroom in range(1, 3):
        while True:
            student_count = int(input(f"Nhập số học viên đi học của lớp {classroom}: "))
            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break 
        if student_count == 0:
            print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        elif student_count < 20:
            print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp cần được nhắc nhở theo dõi")
        else:
            print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định")