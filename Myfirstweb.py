import streamlit as st

# 1. Cấu hình trang web (Thêm icon và tiêu đề trên tab trình duyệt)
st.set_page_config(page_title="Học Python Lớp 4", page_icon="🐍")

# 2. Tiêu đề chính của trang web
st.title("🐍 Chào Mừng Bạn Đến Với Thế Giới Python!")
st.write("Trang web này được tự tay thiết kế bởi một lập trình viên lớp 4 đó nha! 😎")

# Tạo một đường gạch ngang cho đẹp
st.markdown("---")

# 3. Thanh menu bên cạnh để chọn bài học
st.sidebar.header("Danh Mục Bài Học")
bai_hoc = st.sidebar.selectbox(
    "Chọn nội dung bạn muốn đọc:",
    ["1. Python là gì?", "2. Tại sao nên học Python?", "3. Các lệnh Python cơ bản"]
)

# 4. Hiển thị thông tin theo bài học được chọn
if bai_hoc == "1. Python là gì?":
    st.header("1. Python là gì nhỉ?")
    st.write("""
    * **Python** là một ngôn ngữ lập trình cực kỳ nổi tiếng và phổ biến trên thế giới.
    * Nó được chú **Guido van Rossum** tạo ra vào năm 1991. 
    * Tên của nó được đặt theo một nhóm hài mà chú ấy thích, nhưng mọi người thường lấy hình **con rắn khổng lồ** làm biểu tượng cho nó!
    """)
    # Hiện một thông điệp cổ vũ màu xanh lá
    st.success("Python giống như một ngôn ngữ giao tiếp giữa bạn và máy tính vậy!")

elif bai_hoc == "2. Tại sao nên học Python?":
    st.header("2. Tại sao tụi mình nên học Python?")
    st.write("""
    * **Dễ đọc, dễ viết:** Code Python giống như tiếng Anh thông thường vậy, rất dễ hiểu cho các bạn học sinh.
    * **Làm được mọi thứ:** Bạn có thể dùng Python để làm game, làm trang web này, điều khiển robot, hoặc làm trí tuệ nhân tạo (AI).
    * **Cộng đồng lớn:** Có rất nhiều người trên thế giới dùng Python, nên nếu bạn bị lỗi, luôn có người sẵn sàng giúp đỡ!
    """)

elif bai_hoc == "3. Các lệnh Python cơ bản":
    st.header("3. Những câu lệnh Python đầu tiên của bạn")
    st.write("Hãy xem thử những câu lệnh siêu đơn giản này nhé:")
    
    # Hiện code định dạng đẹp mắt
    st.code("""
# Lệnh in chữ ra màn hình
print("Hello World!")

# Lệnh tạo phép tính
ban_kinh = 5
dien_tich = 3.14 * ban_kinh * ban_kinh
    """, language="python")

# 5. Phần tương tác ở cuối trang
st.markdown("---")
st.subheader("✍️ Để lại lời nhắn cho tớ")
loi_nhan = st.text_input("Bạn thấy trang web này thế nào? Hãy nhập ý kiến ở đây nhé:")
if loi_nhan:
    st.balloons() # Thả bong bóng ăn mừng khi có người nhắn tin!
    st.write(f"Cảm ơn bạn đã nhắn: *'{loi_nhan}'*. Tớ sẽ cố gắng nâng cấp web hơn nữa!")