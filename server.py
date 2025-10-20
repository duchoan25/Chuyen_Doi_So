import os
import base64
import json
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import re # Thêm thư viện regex

# Khởi tạo ứng dụng Flask
app = Flask(__name__)
# Cấu hình CORS cho phép frontend gọi API
CORS(app) 

# Lấy API Key từ biến môi trường GEMINI_API_KEY. 
# Nếu không tìm thấy, nó sẽ sử dụng giá trị mặc định.
# LƯU Ý: Đây là một placeholder. Trong môi trường thực tế, bạn cần cấp API Key hợp lệ.
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "AIzaSyBq7NVV8IirWWwYS5HGNUIClaVrkd0We0o")

# --- CẤU HÌNH API GEMINI ---
# Sử dụng mô hình gemini-2.5-flash cho phân tích đa phương tiện (PDF/DOCX)
MODEL_NAME = "gemini-2.5-flash" 
GEMINI_API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"

# --- ROUTE GỐC ĐỂ KIỂM TRA TÌNH TRẠNG SERVER ---
@app.route('/', methods=['GET', 'POST']) # Chấp nhận GET và POST để tránh lỗi 405
def home():
    """Trả về trạng thái hoạt động của server và chỉ dẫn API."""
    return jsonify({
        "status": "Flask Server is Running",
        "message": "Sử dụng POST /analyze_cv (CV cá nhân) hoặc POST /analyze_batch (Danh sách lớn).",
        "api_model": MODEL_NAME
    }), 200
# --------------------------------------------------------

def call_gemini_api(base64_file_data, mime_type, prompt, is_batch=False):
    """Gửi Base64 file và prompt đến Gemini API để phân tích."""
    
    # Định nghĩa cấu trúc JSON đầu ra cho CV (single mode)
    if not is_batch:
        response_schema = {
            "type": "OBJECT",
            "properties": {
                "title": {"type": "STRING", "description": "Tiêu đề ngắn gọn cho bản phân tích CV."},
                "summary": {"type": "STRING", "description": "Tóm tắt tổng quan về điểm mạnh của ứng viên so với vị trí mục tiêu."},
                "strengths": {"type": "ARRAY", "description": "Các điểm mạnh chính (3-4 gạch đầu dòng) được suy luận từ CV.", "items": {"type": "STRING"}},
                "weaknesses": {"type": "ARRAY", "description": "Các điểm yếu hoặc lĩnh vực cần cải thiện (3-4 gạch đầu dòng) trong CV.", "items": {"type": "STRING"}},
                "skill_gaps": {"type": "ARRAY", "description": "Các kỹ năng quan trọng thiếu vắng trong CV so với yêu cầu của vị trí mục tiêu (3-4 gạch đầu dòng).", "items": {"type": "STRING"}},
                "improvement_suggestions": {"type": "ARRAY", "description": "Gợi ý hành động để cải thiện CV và phát triển nghề nghiệp (3-4 gạch đầu dòng).", "items": {"type": "STRING"}}
            },
            "required": ["title", "summary", "strengths", "weaknesses", "skill_gaps", "improvement_suggestions"]
        }
    else:
        # Trong chế độ Batch (danh sách lớn), ta chỉ yêu cầu trả về Markdown thường
        response_schema = None 

    # Xây dựng payload để gửi file và prompt
    payload = {
        
        "contents": [
            {
                "role": "user",
                "parts": [
                    {"text": prompt},
                    {
                        "inlineData": {
                            "mimeType": mime_type,
                            "data": base64_file_data
                        }
                    }
                ]
            }
        ],
        "generationConfig": {
            # Chỉ định JSON schema nếu không phải là batch, ngược lại không chỉ định
            **({"responseMimeType": "application/json", "responseSchema": response_schema} if response_schema else {}) 
        }
    }

    # Bắt đầu gọi API với cơ chế xử lý lỗi chi tiết
    try:
        response = requests.post(GEMINI_API_URL, json=payload, timeout=120) # Tăng timeout cho file lớn
        response.raise_for_status() # Gây ra HTTPError nếu mã trạng thái là 4xx hoặc 5xx
        
        result_json = response.json()
        
        if result_json.get('candidates'):
            raw_content = result_json['candidates'][0]['content']['parts'][0]['text']
            
            if is_batch:
                 # Trả về Markdown text trực tiếp cho Batch mode
                return {"result": raw_content} 
            else:
                # Chuyển đổi JSON string thành Python object cho Single mode
                parsed_result = json.loads(raw_content) 
                return {"result": parsed_result}
        
        return {"error": "AI không trả về nội dung phân tích (candidates)."}

    except requests.exceptions.HTTPError as e:
        error_details = response.text
        app.logger.error(f"Lỗi HTTP {response.status_code} khi gọi API Gemini: {error_details}")
        return {"error": f"Lỗi API Gemini: {response.status_code} - {error_details}"}
    except requests.exceptions.RequestException as e:
        app.logger.error(f"Lỗi kết nối API Gemini: {e}")
        return {"error": f"Lỗi kết nối API: {e}"}
    except json.JSONDecodeError as e:
        raw_content = result_json.get('candidates', [{}])[0].get('content', {}).get('parts', [{}])[0].get('text', 'Không có văn bản trả về.')
        app.logger.error(f"Lỗi phân tích JSON từ AI: {e}. Raw Text: {raw_content[:200]}...")
        return {"error": "AI trả về định dạng JSON không hợp lệ. Vui lòng thử lại. (Kiểm tra xem CV có phải là file văn bản không)"}
    except Exception as e:
        app.logger.error(f"Lỗi không xác định trong call_gemini_api: {e}")
        return {"error": f"Lỗi không xác định: {e}"}


# Hàm xử lý chung để tránh lặp lại code
def process_file_request(request):
    """Xử lý yêu cầu file, chuyển đổi Base64 và xác định MIME type."""
    
    if 'data_file' not in request.files:
        return None, jsonify({"error": "Không tìm thấy file dữ liệu (data_file)."}), 400

    file = request.files['data_file']
    if file.filename == '':
        return None, jsonify({"error": "Tên file không hợp lệ."}), 400

    try:
        file_bytes = file.read()
        MAX_FILE_SIZE = 10 * 1024 * 1024 
        if len(file_bytes) > MAX_FILE_SIZE:
            return None, jsonify({"error": "File quá lớn. Kích thước tối đa được hỗ trợ là 10MB."}), 413 

        base64_data = base64.b64encode(file_bytes).decode('utf-8')
        
        filename_lower = file.filename.lower()
        if filename_lower.endswith('.pdf'):
            mime_type = "application/pdf"
        elif filename_lower.endswith('.docx'):
            mime_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        elif filename_lower.endswith(('.csv', '.xlsx', '.txt')):
             # Đối với file dữ liệu như CSV/XLSX/TXT, ta vẫn dùng MIME cho văn bản/pdf để AI đọc được nội dung
             mime_type = "application/pdf" if filename_lower.endswith('.pdf') else "text/plain"
        else:
            return None, jsonify({"error": "Định dạng file không được hỗ trợ. Vui lòng dùng .pdf, .docx, .csv, .xlsx, hoặc .txt."}), 400

        return base64_data, mime_type, 200

    except Exception as e:
        app.logger.error(f"Lỗi xử lý file: {e}")
        return None, jsonify({"error": f"Lỗi nội bộ máy chủ khi xử lý file: {e}"}), 500


@app.route('/analyze_cv', methods=['POST'])
def analyze_cv_endpoint():
    """Endpoint cho Phân tích CV Cá nhân (Single Mode)."""
    
    # Sử dụng 'data_file' vì search.html sử dụng tên này
    base64_data, mime_type_or_response, status_code = process_file_request(request)
    if status_code != 200:
        return mime_type_or_response, status_code
    mime_type = mime_type_or_response # Đổi tên biến cho rõ ràng

    analysis_prompt = request.form.get('analysis_prompt', 'Phân tích CV') 
    
    # Gọi hàm phân tích với JSON structure (is_batch=False)
    result = call_gemini_api(base64_data, mime_type, analysis_prompt, is_batch=False)
    
    if "error" in result:
        return jsonify(result), 500
    
    # Phân tích CV trả về JSON, cần trả về JSON
    return jsonify(result), 200 

# --- THÊM ROUTE CHO CHẾ ĐỘ BATCH (DANH SÁCH SINH VIÊN) ---
@app.route('/analyze_batch', methods=['POST'])
def analyze_batch_endpoint():
    """Endpoint cho Phân tích Danh sách Sinh viên (Batch Mode)."""
    
    base64_data, mime_type_or_response, status_code = process_file_request(request)
    if status_code != 200:
        # Mime_type_or_response ở đây chứa response jsonify lỗi
        return mime_type_or_response, status_code
    mime_type = mime_type_or_response 

    analysis_prompt = request.form.get('analysis_prompt', 'Phân tích danh sách sinh viên')
    
    # Gọi hàm phân tích với Markdown text (is_batch=True)
    result = call_gemini_api(base64_data, mime_type, analysis_prompt, is_batch=True)
    
    if "error" in result:
        # Nếu có lỗi, trả về JSON lỗi
        return jsonify(result), 500
    
    # Kết quả là Markdown Text (chế độ batch), trả về text thuần túy
    return result.get("result"), 200


# Chạy máy chủ trên cổng 5001
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, debug=True)