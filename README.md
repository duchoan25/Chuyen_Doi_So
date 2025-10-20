<h2 align="center">
    <a href="https://dainam.edu.vn/vi/khoa-cong-nghe-thong-tin">
    🎓 Faculty of Information Technology (DaiNam University)
    </a>
</h2>
<h2 align="center">
    AI PHÂN TÍCH HIỆU QUẢ HOẠT ĐỘNG TRƯỜNG VÀ DOANH NGHIỆP
</h2>
<div align="center">
    <p align="center">
        <img alt="AIoTLab Logo" width="170" src="https://github.com/user-attachments/assets/711a2cd8-7eb4-4dae-9d90-12c0a0a208a2" />
        <img alt="AIoTLab Logo" width="180" src="https://github.com/user-attachments/assets/dc2ef2b8-9a70-4cfa-9b4b-f6c2f25f1660" />
        <img alt="DaiNam University Logo" width="200" src="https://github.com/user-attachments/assets/77fe0fd1-2e55-4032-be3c-b1a705a1b574" />
    </p>

[![AIoTLab](https://img.shields.io/badge/AIoTLab-green?style=for-the-badge)](https://www.facebook.com/DNUAIoTLab)
[![Faculty of Information Technology](https://img.shields.io/badge/Faculty%20of%20Information%20Technology-blue?style=for-the-badge)](https://dainam.edu.vn/vi/khoa-cong-nghe-thong-tin)
[![DaiNam University](https://img.shields.io/badge/DaiNam%20University-orange?style=for-the-badge)](https://dainam.edu.vn)

</div>

---
## 📖 1. Giới thiệu hệ thống
Hệ thống AI - Hợp tác Trường & Doanh nghiệp là một nền tảng demo được thiết kế để kết nối nhà trường và doanh nghiệp, giúp tìm kiếm và phân tích ứng viên tiềm năng một cách nhanh chóng.

Nền tảng này sử dụng mô hình Gemini 2.5 Flash để thực hiện phân tích đa phương tiện (PDF, DOCX, CSV, TXT) của các hồ sơ ứng viên (CV, danh sách sinh viên).
## 🔧 2. Công nghệ sử dụng
Backend (API Server):	Flask (Python)	Khung web micro-framework để xây dựng API server, xử lý các request từ frontend, và quản lý các endpoints như /analyze_cv và /analyze_batch.

Trí tuệ Nhân tạo: (AI)	Gemini API (Google)	Dịch vụ AI cốt lõi để phân tích nội dung các file đa phương tiện (PDF, DOCX) và trả về kết quả phân tích theo cấu trúc JSON hoặc Markdown.

Mô hình AI:	Gemini 2.5 Flash	Mô hình ngôn ngữ lớn được chọn để thực hiện tác vụ phân tích hồ sơ và danh sách sinh viên do khả năng xử lý đa phương tiện hiệu quả.

API Kết nối	requests (Python):	Thư viện HTTP để máy chủ Flask gửi yêu cầu (POST) đến Gemini API URL.

Styling & UI	Bootstrap 5.3.2:	Framework CSS phổ biến để thiết kế giao diện (UI) hiện đại, đáp ứng (responsive), và nhanh chóng cho người dùng.
#### Ngôn ngữ lập trình:
Python được dùng để xây dựng backend API server bằng framework Flask.

HTML (kết hợp với Bootstrap cho styling và JavaScript cho tương tác) được sử dụng để xây dựng giao diện người dùng (frontend).
## 🚀 3. Hình ảnh các chức năng

<p align="center">
  <img src="https://github.com/user-attachments/assets/18df4c31-7531-4086-ba03-e8814cc2001a" alt="Screenshot 2025-10-20 171016" width="800"/>
</p>

<p align="center">
  <em>Hình 1:  Giao diện chính </em>
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/4497be3f-897f-4029-b172-bc10e7919bb0" alt="Screenshot 2025-10-20 171234" width="800"/>
</p>
<p align="center">
  <em> Hình 2: Chức năng tìm việc </em>
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/1fac4422-0c98-4751-a4b6-4a2303284f75" alt="Screenshot 2025-10-20 171459" width="800"/>
</p>
<p align="center">
  <em> Hình 3: AI phân tích CV  - </em>
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/05e7eba0-b34f-44c0-a287-2f273c6a8ddb" alt="Screenshot 2025-10-20 171706" width="800"/>
</p>
<p align="center">
  <em> Hình 5: AI phân tích danh sách sinh viên - </em>
</p>

## 📝 4. Các bước cài đặt
**Bước 1**: Chuẩn bị môi trường
Cài đặt Python: Đảm bảo máy tính của bạn đã cài đặt Python (phiên bản 3.x).

Cài đặt các Thư viện cần thiết: Mở Terminal hoặc Command Prompt, di chuyển đến thư mục chứa file server.py và chạy lệnh sau để cài đặt các thư viện Python:
"pip install Flask flask-cors requests"

**Bước 2**: Thiết lập Gemini API Key

    Lấy API Key: Truy cập trang web của Google AI để tạo và lấy khóa API Gemini.

Cấu hình Key (Quan trọng): Bạn cần đặt API Key này vào một biến môi trường tên là GEMINI_API_KEY.
    Trong Windows (Command Prompt): set GEMINI_API_KEY="YOUR_ACTUAL_GEMINI_API_KEY"
 
**Bước 3**: Khởi chạy Backend Server

      Trong Terminal/Command Prompt (vẫn ở thư mục chứa server.py), chạy file server:
                "python server.py"

## 📝 5. Thông tin cá nhân
**Mọi Thắc Mắc Vui Lòng Liên Hệ Theo Thông Tin Bên Dưới Dưới**

**SDT**: 0971100154
**EMAIL**: nguyenduchoan2050@gmail.com
    
© 2025 AIoTLab, Faculty of Information Technology, DaiNam University. All rights reserved.

---
