import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Cấu hình trang (Design Thinking: Tạo hiệu ứng thị giác chuyên nghiệp)
st.set_page_config(page_title="Báo Cáo Lead BĐS", page_icon="🏢", layout="wide")

# 2. Xử lý Logic chấm điểm theo bộ tiêu chí
def score_lead(description):
    if not isinstance(description, str):
        return 0, "Tiềm năng"
    
    desc_lower = description.lower()
    score = 0
    
    # Tiêu chí cộng 50 điểm
    vip_keywords = ["20 tỷ", "tài chính mạnh", "không thành vấn đề", "ngân sách mở", 
                    "biệt thự đơn lập", "penthouse", "shophouse", "quỹ đất công nghiệp", "sàn văn phòng",
                    "quận 1", "ven sông", "vinhomes ocean park", "phú mỹ hưng",
                    "chủ doanh nghiệp", "nhà đầu tư", "mua sỉ", "số lượng lớn",
                    "pháp lý chuẩn", "sổ hồng riêng", "gặp trực tiếp chủ đầu tư"]
    
    for kw in vip_keywords:
        if kw in desc_lower:
            score += 50
            
    # Tiêu chí trừ 50 điểm
    trash_keywords = ["giá thấp vô lý", "vài trăm triệu", 
                      "nhầm số", "không có nhu cầu", "dữ liệu cũ", "nhầm ngành",
                      "hỏi giá cho vui", "chưa có ý định mua", "thái độ không hợp tác",
                      "bảo hiểm", "vay vốn", "mời chào dịch vụ",
                      "thuê bao", "không bắt máy", "không phản hồi zalo"]
                      
    for kw in trash_keywords:
        if kw in desc_lower:
            score -= 50
            
    # Phân loại
    if score >= 50:
        return score, "🌟 VIP"
    elif score < 0:
        return score, "🗑️ Rác"
    else:
        return score, "✅ Tiềm năng"

# 3. Kéo dữ liệu từ Google Sheet
@st.cache_data(ttl=600) # Lưu cache 10 phút để tối ưu tốc độ
def load_data():
    # ID của Google Sheet được lấy từ hệ thống
    sheet_id = "1U3vT7Dnksm8NvPK_NW5BgzV9ohNK7tjJJvSAZUtP7vY"
    url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv"
    try:
        df = pd.read_csv(url)
        # Bỏ qua các dòng trống
        df = df.dropna(how='all')
        return df
    except Exception as e:
        st.error(f"Lỗi tải dữ liệu: Vui lòng kiểm tra lại quyền truy cập (Share) của Google Sheet. Chi tiết: {e}")
        return pd.DataFrame()

# 4. Giao diện hiển thị Bảng điều khiển (Dashboard)
st.title("📊 Bảng Điều Khiển: Chấm Điểm Khách Hàng Tiềm Năng")
st.markdown("Hệ thống tự động đọc mô tả nhu cầu và chấm điểm phân loại khách hàng dựa trên tiêu chí nội bộ.")

df = load_data()

if not df.empty and 'nhu_cau_mo_ta' in df.columns:
    # Thực thi tính điểm
    df[['Điểm Hệ Thống', 'Phân Loại Đầu Ra']] = df.apply(lambda row: pd.Series(score_lead(row['nhu_cau_mo_ta'])), axis=1)
    
    # Tính toán Metric
    total_leads = len(df)
    vip_leads = len(df[df['Phân Loại Đầu Ra'] == '🌟 VIP'])
    potential_leads = len(df[df['Phân Loại Đầu Ra'] == '✅ Tiềm năng'])
    trash_leads = len(df[df['Phân Loại Đầu Ra'] == '🗑️ Rác'])
    
    st.markdown("### 1. Tổng Quan Lead (Overview)")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Tổng số Lead đã xử lý", total_leads)
    col2.metric("🌟 Khách VIP (>= 50 điểm)", vip_leads)
    col3.metric("✅ Tiềm năng (0-49 điểm)", potential_leads)
    col4.metric("🗑️ Rác (< 0 điểm)", trash_leads)
    
    st.markdown("---")
    
    # Biểu đồ và Bảng dữ liệu song song
    col_chart, col_data = st.columns([1, 2])
    
    with col_chart:
        st.markdown("### 2. Tỷ lệ Phân bổ")
        # Sử dụng Plotly để vẽ biểu đồ tròn chuẩn doanh nghiệp
        fig = px.pie(
            names=['VIP', 'Tiềm năng', 'Rác'], 
            values=[vip_leads, potential_leads, trash_leads],
            color_discrete_sequence=['#FF4B4B', '#0068C9', '#83C9FF']
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col_data:
        st.markdown("### 3. Danh sách Đã Chấm Điểm (Real-time)")
        # Sắp xếp hiển thị VIP lên đầu
        df_sorted = df.sort_values(by='Điểm Hệ Thống', ascending=False)
        st.dataframe(df_sorted, use_container_width=True, height=400)
else:
    st.warning("⚠️ Không tìm thấy dữ liệu hoặc cột 'nhu_cau_mo_ta'. Vui lòng kiểm tra lại Cấu trúc Google Sheet.")
