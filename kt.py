student_list = [
    {"id": "SV001", "name": "Nguyen Van A", "math": 8.5, "physics": 7.0, "chemistry": 9.0, "avg": 8.17, "rank": "Giỏi"}
]

def get_rank(avg):
    if avg >= 8.0: return "Giỏi"
    if avg >= 7.0: return "Khá"
    if avg >= 5.0: return "Trung bình"
    return "Yếu"

def display_student(s_list):
    print("\n==== DANH SÁCH SINH VIÊN ====")
    for i in range(len(s_list)):
        s = s_list[i]
        print(f"{i+1}. Mã: {s['id']} | Tên: {s['name']} | TB: {s['avg']} | Xếp loại: {s['rank']}")

def add_student(s_list):
    print("\n==== THÊM SINH VIÊN ====")
    id = input("Nhập mã: ")
    name = input("Nhập tên: ")
    math = float(input("Nhập điểm Toán: "))
    physics = float(input("Nhập điểm Lý: "))
    chemistry = float(input("Nhập điểm Hóa: "))
    
    avg = (math + physics + chemistry) / 3
    rank = get_rank(avg)
    
    new_student = {"id": id, "name": name, "math": math, "physics": physics, "chemistry": chemistry, "avg": avg, "rank": rank}
    s_list.append(new_student)
    print("Thêm thành công!")

def delete_student(s_list):
    id = input("Nhập mã cần xóa: ")
    for i in range(len(s_list)):
        if s_list[i]["id"] == id:
            s_list.pop(i)
            print("Đã xóa!")
            return
    print("Không tìm thấy!")

def search_student(s_list):
    key = input("Nhập mã hoặc tên cần tìm: ")
    for s in s_list:
        if key in s["id"] or key in s["name"]:
            print(f"Tìm thấy: {s['name']} | TB: {s['avg']}")

def main():
    while True:
        print("\n====Thông tin sinh viên====")
        print("1.Hiển thị danh sách sinh viên ")
        print("2.Tiếp nhận sinh viên ")
        print("3.cập nhật kết quả học tập")
        print("4.Xóa sinh viên")
        print("5.Tìm kiếm sinh viên")
        print("6.Thống kê điểm TB")
        print("7.Phân loại học lực")
        print("8.Thoát")
        choice = input("Chọn: ")
        if choice == '1': display_student(student_list)
        elif  choice == '2': add_student(student_list)
        elif  choice == '3': delete_student(student_list)
        elif  choice == '4': search_student(student_list)
        elif  choice == '5': break

if __name__ == "__main__":
    main()