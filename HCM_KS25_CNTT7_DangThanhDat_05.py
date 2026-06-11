tasks = []

def calculate_progress(worked_date, complete_date):
    return worked_date - complete_date

def classify_regulations(progress_difference):
    if (progress_difference < 0):
        return "Hoàn thành sớm"
    elif (progress_difference == 0):
        return "Bình thường"
    elif (progress_difference > 0 and progress_difference < 4):
        return "Cần tăng tốc"
    else:
        return "Quá hạn"

def show_tasks(task_list):
    if(len(task_list) == 0):
        print("Danh sách công việc đang trống!")
        return

    print("===DANH SÁCH CÔNG VIỆC===")
    print(f"{'ID':<8}|{'Công việc':<20}|{'Nhân viên':<20}|{'Ngày dự kiến':<15}|{'Ngày thực tế':<15}|{'Chênh lệch':<15}|{'Trạng thái tiến độ':<20}")
    for task in task_list:
        print(f"{task.get('id'):<8}|{task.get('mission'):<20}|{task.get('staff'):<20}|{task.get('complete_date'):<15}|{task.get('worked_date'):<15}|{task.get('progress'):<20}")

def add_task(task_list):
    id = input("Nhập mã công việc:").strip()
    # if (tasks["id"] == id):
    #     print("Mã công việc đã tồn tại!")
    #     return
    
    if (id == ""):
        print("Mã công việc không được để trống!")
        return
    
    mission = input("Nhập tên công việc:").strip()
    if (mission == ""):
        print("Tên công việc không được để trống!")
        return
    
    staff = input("Nhập tên nhân viên thực hiện:").strip()
    if (staff == ""):
        print("Tên nhân viên không được để trống!")
        return
    
    try:
        complete_date = int(input("Nhập số ngày dự kiến hoàn thành:"))
        worked_date = int(input("Nhập số ngày thực tế đã làm:"))
    except:
        print("Số ngày phải là số nguyên")
        return
    
    if (complete_date <= 0):
        print("Số ngày dự kiến phải lớn hơn 0!")
        return
    
    
    if (worked_date < 0):
        print("Số ngày thực tế phải lớn hơn hoặc bằng 0!")
        return
    
    progress_difference = calculate_progress(worked_date, complete_date)

    progress_status = classify_regulations(progress_difference)

    tasks.append(task_list)

    print("Thêm mới thành công!")

def update_progress(task_list):
    task_id = input("Nhập mã công việc cần cập nhập").strip()
    if (tasks['id'] != task_id):
        print("Mã công việc không tồn tại!")
        return
    
    
def delete_progress(task_list):
    task_id = input("Nhập mã công việc cần xóa:").strip()
    if (tasks['id'] != task_id):
        print("Mã công việc không tồn tại!")
        return
    choose = input("Bạn có chắc xóa công việc này khỏi dự án không? (Y/N):")
    
    for task in task_list:
        if (task['id'] == task_id):
            if choose == "Y":
                tasks.remove(task_list)
            elif choose == "N":
                print("Dự án sẽ không xóa!")
                break

def main():
    while True:
        choice = input("""
=====================================
          QUẢN LÝ CÔNG VIỆC
=====================================
1. Hiển thị danh sách công việc
2. Thêm mới công việc
3. Cập nhập tiến độ thực tế
4. Xóa công việc khỏi dự án
5. Tìm kiếm công việc
6. Thống kê trạng thái tiến độ
7. Phân loại tiến độ tự động
8. Thoát chương trình     
=====================================
> Nhập lựa chọn của bạn:""")
        
        match choice:
            case "1":
                show_tasks(tasks)

            case "2":
                add_task(tasks)

            case "3":
                update_progress(tasks)

            case "4":
                delete_progress(tasks)

            case "5":
                pass

            case "6":
                pass

            case "7":
                pass

            case "8":
                print("Thoát chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn lại")
                return

main()