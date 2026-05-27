user_name = ""
title = ""
desc = ""
hashtag_list = "" 

while True:
    print('''Hệ thống quản lý nội dung TikTok
1. Nhập và phân tích thông tin video
2. Chuẩn hóa tên tài khoản
3. Kiểm tra tính hợp lệ của hashtag
4. Tìm kiếm và thay thế từ khóa trong mô tả
5. Thoát chương trình''')
    choice = int(input('Mời bạn chọn chức năng (1-5): '))
    print()

    match choice:
        case 1:
            user_name = input('Tên tài khoản người đăng video: ').strip()
            while user_name == '':
                print('Tên tài khoản không được rỗng!')
                user_name = input('Tên tài khoản người đăng video: ').strip()
            title = input('Tiều đề video: ').strip().title()
            while title == '':
                print('Tiêu đề video không được rỗng!')
                title = input('Tiêu đề video: ').strip()
            desc = input('Mô tả video: ').strip()
            hashtag_list = input('Danh sách hashtag, cách nhau bởi dấu phẩy: ').strip()
            hashtag = hashtag_list.split(',')
            count_words = len(desc.split())
            print()
            print(f'Tên tài khoản: {user_name}')
            print(f'Tiêu đề: {title}')
            print(f'Mô tả: {desc}')
            print(f'Độ dài mô tả video: {len(desc)}')
            print(f'Số lượng từ trong mô tả video: {count_words}')
            print(f'Danh sách hashtag: {hashtag_list}')
            print(f'Số lượng hashtag: {len(hashtag)}')
            print(f'Mô tả video được chuyển toàn bộ sang chữ thường: {desc.lower()}')
            print(f'Mô tả video được chuyển toàn bộ sang chữ hoa: {desc.upper()}')
            print()
        case 2:
            if not user_name:
                print('Chưa nhập dữ liệu!')
            else:
                print(f'Tên tài khoản ban đầu: {user_name}')
                print(f'Tên tài khoản sai khi được chuẩn hóa: {'@'+user_name.lower()}')
            print()
        case 3:
            flag = True
            hashtag_check = input('Nhập 1 hashtag: ').strip()
            if hashtag_check == '':
                flag = False
                message = 'Rỗng'
            if not len(hashtag_check) > 2 and hashtag_check[0] == '#':
                flag = False
            if not hashtag_check[0] == '#':
                flag = False
                message = 'Không bắt đầu bằng #'
                message = 'Ít nhất 2 ký tự và bao gồm #'
            if not (hashtag_check[1:].replace('_','').isalnum()) and hashtag_check[0] == '#':
                message = 'Là số, chữ hoặc dấu _ sau #'
                flag = False
            if not flag:
                print(f'Hashtag không hợp lệ ({message})')
            else:
                print('Hashtag hợp lệ!')
                hashtag_list += hashtag_check
            print()
        case 4:
            if not desc:
                print('Chưa nhập mô tả!')
            else: 
                key_word = input('Từ khóa cần tìm trong mô tả: ')
                replace_word = input('Từ khóa thay thế: ')
                if key_word in desc:
                    new_desc = desc.replace(key_word, replace_word)
                    print(new_desc)
                    count = desc.count(key_word)
                    print(f'Số lần từ khóa cần tìm xuất hiện: {count}')
                else:
                    print('Không tìm thấy!')
            print()
        case 5:
            print('Thoát chương trình')
            print()
            break
        case _:
            print('Lựa chọn không hợp lệ!')
                
# Phân tích Input/Output: Input là các chuỗi ký tự (Tên, Tiêu đề,
# Mô tả, Hashtag) từ người dùng; Output là các thông tin đã chuẩn
# hóa, thống kê số lượng và kết quả xử lý chuỗi theo yêu cầu.

# Đề xuất giải pháp: Sử dụng vòng lặp while True kết hợp 
# match-case để tạo menu; dùng các phương thức strip(), 
# title(), lower(), upper(), replace(), split(), count() và 
# kiểm tra dữ liệu bằng if-else.