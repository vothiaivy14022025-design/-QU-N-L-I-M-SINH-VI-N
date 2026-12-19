import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Thiết lập cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Tạo dữ liệu 10 sinh viên
data = {
    "Họ và tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Điểm chuyên cần": [8, 9, 7, 9.5, 8, 6, 9, 7.5, 8, 9.5],
    "Điểm giữa kỳ": [7.5, 8, 6.5, 9, 7, 4.5, 8.5, 7, 7.5, 9],
    "Điểm cuối kỳ": [8, 8.5, 6, 9, 7, 4, 8.5, 6.5, 7.5, 9.5]
}

df = pd.DataFrame(data, index=range(1, 11))
df.index.name = "STT"

# Tính điểm tổng kết
df["Điểm tổng kết"] = (
    0.2 * df["Điểm chuyên cần"] + 
    0.3 * df["Điểm giữa kỳ"] + 
    0.5 * df["Điểm cuối kỳ"]
).round(2)

# Xếp loại sinh viên
def xeploaisv(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Điểm tổng kết"].apply(xeploaisv)

# 2. Hiển thị bảng điểm của 10 sinh viên
st.subheader("1. Bảng điểm tổng hợp của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 3. Thống kê lớp học
st.subheader("2. Thống kê kết quả học tập")
dtb = df["Điểm tổng kết"].mean()
svcaonhat = df.loc[df["Điểm tổng kết"].idxmax()]
svthapnhat = df.loc[df["Điểm tổng kết"].idxmin()]
sosv = (df["Điểm tổng kết"] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{dtb:.2f}")
    st.metric("Sinh viên điểm cao nhất", f"{svcaonhat['Họ và tên']} ({svcaonhat['Điểm tổng kết']} đ)")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{sosv}/{len(df)} SV")
    st.metric("Sinh viên điểm thấp nhất", f"{svthapnhat['Họ và tên']} ({svthapnhat['Điểm tổng kết']} đ)")

# 4. Tra cứu điểm từng sinh viên bằng Selectbox
st.subheader("3. Tra cứu chi tiết theo sinh viên")
chon_sv = st.selectbox("Chọn sinh viên cần xem điểm:", df["Họ và tên"])
thong_tin_sv = df[df["Họ và tên"] == chon_sv].iloc[0]

st.info(f"""
**Họ và tên:** {thong_tin_sv['Họ và tên']}  
- **Điểm chuyên cần:** {thong_tin_sv['Điểm chuyên cần']}  
- **Điểm giữa kỳ:** {thong_tin_sv['Điểm giữa kỳ']}  
- **Điểm cuối kỳ:** {thong_tin_sv['Điểm cuối kỳ']}  
- **Điểm tổng kết:** {thong_tin_sv['Điểm tổng kết']}  
- **Xếp loại:** {thong_tin_sv['Xếp loại']}
""")

# 5. Biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(df["Họ và tên"][::-1], df["Điểm tổng kết"][::-1], color="#5B9BF8", height=0.6)

ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=13, fontweight="bold")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10.5)
ax.set_xticks([0, 2.5, 5, 7.5, 10])
ax.grid(axis="x", linestyle="--", alpha=0.5)

for bar in bars:
    width = bar.get_width()
    ax.text(width + 0.15, bar.get_y() + bar.get_height()/2, f"{width:.2f}", va="center", fontsize=9)

plt.tight_layout()
st.pyplot(fig)

# 6. Chân trang hiển thị họ tên và MSSV cỡ chữ nhỏ
st.markdown("---")
st.caption("Người thực hiện: Võ Thị Ái Vy - MSSV: 082308007851")