from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6 import uic
import sys
from PyQt6.QtCore import Qt, QTimer

import webbrowser
import pygame
import re

# Dictionary: Phương pháp học & cách thực hiện
study_methods = {
    "Tăng tập trung, tránh mệt mỏi": ("Pomodoro", "Học 25 phút, nghỉ 5 phút. Sau 4 lần, nghỉ 15-30 phút."),
    "Ghi nhớ lâu hơn, chủ động kiểm tra": ("Active Recall","Thời gian khuyến cáo là 30 phút","Tự kiểm tra mà không nhìn tài liệu."),
    "Học hiệu quả, nhớ lâu dài": ("Spaced Repetition","Thời gian khuyến cáo là 45 phút","Ôn tập kiến thức theo khoảng cách tăng dần."),
    "Dễ hiểu, trực quan, sáng tạo": ("Mind Mapping","Thời gian khuyến cáo là 20 phút", "Tóm tắt nội dung bằng sơ đồ tư duy." ),
    "Hiểu sâu, phát hiện lỗ hổng kiến thức": ("Feynman Technique","Thời gian khuyến cáo là 15 phút","Giải thích lại bằng ngôn ngữ đơn giản."),
    "Chuyển từ học thụ động sang chủ động": ("Học bằng cách dạy","Thời gian khuyến cáo là 30 phút", "Dạy lại người khác để hiểu sâu hơn."),
    "Làm chủ thông tin khi đọc": ("SQ3R","Thời gian khuyến cáo là 40 phút", "Đọc lướt, đặt câu hỏi, đọc kỹ, nhắc lại và ôn tập." ),
    "Tóm tắt nội dung hiệu quả": ("Cornell Note-Taking","Thời gian khuyến cáo là 35 phút", "Ghi chú thành 3 phần: từ khoá, nội dung, tóm tắt."),
    "Ghi nhớ nhanh, dễ dàng": ("Mnemonics","Thời gian khuyến cáo là 10 phút", "Dùng hình ảnh, câu chuyện, chữ viết tắt để nhớ lâu."),
    "Học đan xen để nâng cao tư duy": ("Interleaving","Thời gian khuyến cáo là 60 phút", "Học đan xen nhiều môn hoặc chủ đề khác nhau."),
    "Học qua thực hành, dự án thực tế": ("Project-Based Learning","Thời gian khuyến cáo là 90 phút", "Áp dụng kiến thức bằng cách thực hiện dự án."),
    "Học bằng video trực quan": ("Học qua video","Thời gian khuyến cáo là 45 phút" "Xem video học tập trên YouTube hoặc nền tảng khác."),
    "Học nhanh với thẻ ghi nhớ": ("Học bằng flashcard","Thời gian khuyến cáo là 20 phút", "Dùng thẻ ghi nhớ để ôn tập nhanh và hiệu quả."),
    "Hệ thống flashcard giúp ghi nhớ hiệu quả": ("Phương pháp Leitner","Thời gian khuyến cáo là 30 phút", "Lặp lại thẻ ghi nhớ theo cấp độ."),
    "Học thông qua âm nhạc": ("Học qua âm nhạc","Thời gian khuyến cáo là 30 phút", "Nghe nhạc không lời giúp tăng tập trung."),
    "Tối ưu quá trình đọc sách": ("Phương pháp PQ4R","Thời gian khuyến cáo là 50 phút", "Preview, Question, Read, Reflect, Recite, Review."),
    "Linh hoạt, học không gián đoạn": ("Flowtime","Thời gian khuyến cáo là 30 phút", "Học liên tục khi tập trung, nghỉ khi cảm thấy mệt.")
}

# Dictionary: Thời gian mặc định của từng phương pháp (giây)
study_times = {
    "Pomodoro": 1500,  # 25 phút
    "Flowtime": 3000,  # 50 phút
    "Active Recall": 1800,  # 30 phút
    "Spaced Repetition": 2700,  # 45 phút
    "Feynman Technique": 900,  # 15 phút
    "SQ3R": 2400,  # 40 phút
    "Mind Mapping": 1200,  # 20 phút
    "Cornell Note-Taking": 2100,  # 35 phút
    "Mnemonics": 600,  # 10 phút
    "Học bằng cách dạy": 1800,  # 30 phút
    "Interleaving": 3600,  # 60 phút
    "Project-Based Learning": 5400,  # 90 phút
    "Học qua video": 2700,  # 45 phút
    "Học bằng flashcard": 1200,  # 20 phút
    "Phương pháp Leitner": 1800,  # 30 phút
    "Học qua âm nhạc": 3600,  # 60 phút
    "Phương pháp PQ4R": 3000,# 50 phút
    "Phương pháp test": 1,  
}

class Home(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("ui/home.ui", self)
        self.msg = QMessageBox()

        # Điều hướng trang
        self.ui.btnNavHome.clicked.connect(lambda: self.handleChangePage(0))
        self.ui.btnNavSr.clicked.connect(lambda: self.handleChangePage(1))
        self.ui.btnNavSetting.clicked.connect(lambda: self.handleChangePage(2))
        self.ui.btnNavHow.clicked.connect(lambda: self.handleChangePage(3))
        self.ui.btnLogout.clicked.connect(self.handleLogout)
        self.ui.pushReset.clicked.connect(self.reset)
        # Tìm kiếm Google
        self.ui.btnSR.clicked.connect(self.SRR)
        self.ui.btnSR_2.clicked.connect(self.SRR2)

        # Bộ đếm thời gian
        self.timer = QTimer(self)
        self.ui.startButton.clicked.connect(self.start_timer)
        self.ui.pauseButton.clicked.connect(self.dung)
        self.set_time(0) # 50 phút mặc định
        self.timer.timeout.connect(self.update_timer)
        self.ui.startButton_2.clicked.connect(self.dung2)
        # ComboBox phương pháp học
        self.ui.comboBoxStudy.addItems(study_methods.keys())
        self.ui.comboBoxStudy.currentIndexChanged.connect(self.show_message)
        # ComboBox thời gian (chứa cả tên phương pháp & thời gian)
        self.update_time_comboBox()
        self.ui.startButton_3.clicked.connect(self.dung3)
        # Nút áp dụng thời gian
        self.ui.btnApplyTime.clicked.connect(self.apply_study_time)

    def handleLogout(self):
        """Đăng xuất"""
        self.close()
        loginPage.show()

    def handleChangePage(self, index):
        """Chuyển trang"""
        self.ui.stackedWidget.setCurrentIndex(index)

    def update_time_comboBox(self):
        """Cập nhật ComboBox thời gian (chứa tên phương pháp + thời gian)"""
        self.ui.comboBoxTime.clear()

        for method, seconds in study_times.items():
            minutes = seconds // 60  # Đổi giây thành phút
            self.ui.comboBoxTime.addItem(f"{method} - {minutes} phút")

    def apply_study_time(self):
        """Đặt thời gian theo phương pháp chọn trong ComboBoxTime"""
        selected_text = self.ui.comboBoxTime.currentText()
        if not selected_text:
            return

        # Lấy tên phương pháp từ chuỗi "Pomodoro - 25 phút"
        method_name = selected_text.split(" - ")[0]
        if method_name in study_times:
            time_seconds = study_times[method_name]  # Lấy thời gian từ dictionary
            self.set_time(time_seconds)
            QMessageBox.information(self, "Thời gian đã đặt", f"Đã đặt thời gian {time_seconds // 60} phút.")

    def set_time(self, total_seconds):
        """Thiết lập thời gian"""
        self.remaining_time = total_seconds
        self.update_display()

    def update_display(self):
        """Cập nhật hiển thị đồng hồ"""
        hours = self.remaining_time // 3600
        minutes = (self.remaining_time % 3600) // 60
        seconds = self.remaining_time % 60
        self.ui.h.setText(f"{hours:02d}")
        self.ui.m.setText(f"{minutes:02d}")
        self.ui.s.setText(f"{seconds:02d}")

    def start_timer(self):
        """Bắt đầu đếm ngược"""
        if not self.timer.isActive():
            self.timer.start(1000)
        pygame.mixer.init()
        pygame.mixer.music.load("music/1 Hour Lofi Vibes - Deep Focus & Relax - No Lyrics.mp3")  # Đảm bảo file nhạc có trong thư mục
        pygame.mixer.music.play(-1)

    def update_timer(self):
        """Cập nhật thời gian sau mỗi giây"""
        if self.remaining_time > 0 :
            self.remaining_time -= 1
            self.update_display()
        else:
            self.timer.stop()
        # Dừng nhạc nền
            pygame.mixer.music.stop()

            # Phát âm thanh cảnh báo (không chặn luồng, nên sẽ vang ngay lập tức)
            pygame.mixer.init()
            pygame.mixer.music.load("music/chuong.mp3")  # File âm thanh cảnh báo .wav
            pygame.mixer.music.play()
            # Hiện popup ngay sau đó (sẽ hiển thị trong khi chuông đang kêu)
            QMessageBox.information(self, "Thông báo", "⏰ Hết giờ rồi! Nghỉ ngơi một chút nha ~")
        
    def dung2(self):
        pygame.mixer.init()
        pygame.mixer.music.stop 

    def dung3(self):
        pygame.mixer.init()
        pygame.mixer.music.load("music/1 Hour Lofi Vibes - Deep Focus & Relax - No Lyrics.mp3")  # Đảm bảo file nhạc có trong thư mục
        pygame.mixer.music.play(-1)


    def dung(self):
        """Dừng đếm ngược"""
        self.timer.stop()
        pygame.mixer.init()
        pygame.mixer.music.stop 

    def show_message(self):
        """Hiển thị cách thực hiện phương pháp học"""
        selected_method = self.ui.comboBoxStudy.currentText()
        if selected_method in study_methods:
            details = study_methods[selected_method]
            QMessageBox.information(self, "Cách thực hiện", f"Phương pháp: {selected_method}\n\n{details}")

    def SRR(self):
        """Tìm kiếm nhạc"""
        query = self.ui.SR.text()
        if query:
            url = f"https://open.spotify.com/search/{query.replace(' ', '%20')}"
            webbrowser.open(url)
    
    def SRR2(self):
        query = self.ui.txtSRR.text()  # Lấy nội dung tìm kiếm từ ô nhập
        if query:
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)  # Mở kết quả tìm kiếm trên Google

    def reset(self):
        self.set_time(0)

def keyPressEvent(self, event):
    if event.key() == Qt.Key.Key_Escape:
        self.close()
    elif event.key() == Qt.Key.Key_Return:
        self.SRR2()
        self.SRR()


class Login(QMainWindow):
    def __init__(self):
       super().__init__()
       self.ui = uic.loadUi("ui/login.ui", self)
       self.msg = QMessageBox()
       self.ui.btnLogin.clicked.connect(self.handleLogin)
       self.ui.btnLo.clicked.connect(self.handleLo)

    def handleLo(self):
        self.close()
        registerPage.show()

    def handleLogin(self):
        email = self.ui.txtEmail.text()
        password = self.ui.txtPassword.text()
        checkbox = self.ui.checkBox.checkState()

        if not email.strip() or not password.strip():
            self.msg.setText("Email hoặc mật khẩu không được để trống")
            self.msg.exec()
            return
        
        if checkbox != Qt.CheckState.Checked:
            self.msg.setText("Bạn phải đồng ý điều khoản!")
            self.msg.exec()
            return
    
        if email.strip() == "admin" and password.strip() == "123":
            self.msg.setText("Đăng nhập thành công!")
            self.msg.exec()
            homePage.show()
            self.close()
            return
        if not email.strip():
            self.msg.setText("Email không được để trống")
            self.msg.exec()
            return

        if not password.strip():
            self.msg.setText("Password không được để trống")
            self.msg.exec()  
            return

        if not checkbox == Qt.CheckState.Checked:
            self.msg.setText("Sao mày không đồng ý???")
            self.msg.exec()  
            return

        if not self.is_valid_email(email):  # Kiểm tra email trong lớp Register
            self.msg.setText("Email không hợp lệ. Vui lòng nhập lại.")
            self.msg.exec()
            return

    def is_valid_email(self, email):
        """Kiểm tra xem email có hợp lệ không"""
        email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
        return re.match(email_regex, email) is not None
    
    
    def keyPressEvent(self,event):
        if event.key()==Qt.Key.Key_Escape:
            self.close()
    
    def keyPressEvent(self,event):
        if event.key()==Qt.Key.Key_Return:
            self.handleLogin()
    


class Register(QMainWindow):
    def __init__(self):
       super().__init__()
       self.ui=uic.loadUi("ui/register.ui",self)
       self.msg=QMessageBox()
       self.ui.btnRegister.clicked.connect(self.handleRegister)
       self.ui.btnLoo.clicked.connect(self.handleLoo)
    def handleLoo(self):
        registerPage.close()
        loginPage.show()
    
class Register(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("ui/register.ui", self)
        self.msg = QMessageBox()
        self.ui.btnRegister.clicked.connect(self.handleRegister)
        self.ui.btnLoo.clicked.connect(self.handleLoo)

    def handleLoo(self):
        registerPage.close()
        loginPage.show()

    def handleRegister(self):
        checkbox = self.ui.checkBox.checkState()
        email = self.ui.txtEmail.text()
        password = self.ui.txtPassword.text()
        name = self.ui.txtName.text()

        if not name.strip():
            self.msg.setText("Tên không được để trống")
            self.msg.exec()
            return

        if not email.strip():
            self.msg.setText("Email không được để trống")
            self.msg.exec()
            return

        if not password.strip():
            self.msg.setText("Password không được để trống")
            self.msg.exec()  
            return

        if not checkbox == Qt.CheckState.Checked:
            self.msg.setText("Sao mày không đồng ý???")
            self.msg.exec()  
            return

        if not self.is_valid_email(email):  # Kiểm tra email trong lớp Register
            self.msg.setText("Email không hợp lệ. Vui lòng nhập lại.")
            self.msg.exec()
            return

        self.msg.setText(f"Chào mừng {name} đến với Focused Time , hy vọng Focused Time có thể giúp cậu cải thiện khả năng học tập và có thành tích tốt💕")
        self.msg.exec()
        homePage.show()
        self.close()

    def is_valid_email(self, email):
        """Kiểm tra xem email có hợp lệ không"""
        email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
        return re.match(email_regex, email) is not None

    
    def keyPressEvent(self,event):
        if event.key()==Qt.Key.Key_Escape:
            self.close()
    
    def keyPressEvent(self,event):
        if event.key()==Qt.Key.Key_Return:
            self.handleRegister()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    loginPage = Login()
    homePage = Home()
    registerPage = Register()
    loginPage.show()
    app.exec()
