print('--- hệ thống khai báo nhân sự mới---')
number=int(input('mời nhập số lượng nhân viên :'))
while number >0:
    print(f'[Thành công] Đã ghi nhận yêu cầu phát tài sản cho{number}')

    
print('[Lỗi] số lượng không hợp lệ ! vui lòng nhập số lớn hơn 0.')
'''
Phân tích Input/Output: Input người dùng nhập là kiểu int 
Output in ra : [Thành công] Đã ghi nhận yêu cầu phát tài sản cho{number}'
                [Lỗi] số lượng không hợp lệ ! vui lòng nhập số lớn hơn 0.
   Đề xuất 2 giải pháp: Sử dụng vòng lặp vô hạn
                        Sử dụng vòng lặp kiểm tra điều kiện trực tiếp
    chốt lựa chọn 1 vì giúp code sạch hơn tránh việc lặp lại                        
'''