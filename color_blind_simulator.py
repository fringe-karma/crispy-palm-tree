import streamlit as st
import numpy as np
from io import BytesIO
from PIL import Image

def simulate_protanopia(image_array):
    """模拟红色盲（Protanopia）"""
    r, g, b = image_array[:, :, 0], image_array[:, :, 1], image_array[:, :, 2]
    
    r_new = 0.567 * r + 0.433 * g
    g_new = 0.558 * r + 0.442 * g
    b_new = 0.242 * r + 0.758 * b
    
    result = np.stack([r_new, g_new, b_new], axis=2)
    return np.clip(result, 0, 255).astype(np.uint8)

def simulate_deuteranopia(image_array):
    """模拟绿色盲（Deuteranopia）"""
    r, g, b = image_array[:, :, 0], image_array[:, :, 1], image_array[:, :, 2]
    
    r_new = 0.625 * r + 0.375 * g
    g_new = 0.700 * r + 0.300 * g
    b_new = 0.300 * g + 0.700 * b
    
    result = np.stack([r_new, g_new, b_new], axis=2)
    return np.clip(result, 0, 255).astype(np.uint8)

def simulate_tritanopia(image_array):
    """模拟蓝色盲（Tritanopia）"""
    r, g, b = image_array[:, :, 0], image_array[:, :, 1], image_array[:, :, 2]
    
    r_new = r
    g_new = 0.143 * r + 0.857 * g
    b_new = 0.857 * g + 0.143 * b
    
    result = np.stack([r_new, g_new, b_new], axis=2)
    return np.clip(result, 0, 255).astype(np.uint8)

def main():
    st.title("Color Vision Deficit Simulation")
    st.markdown("上传一张彩色图片，模拟色盲患者眼中的视觉效果")
    
    color_blind_types = {
        "红色盲 (Protanopia)": simulate_protanopia,
        "绿色盲 (Deuteranopia)": simulate_deuteranopia,
        "蓝色盲 (Tritanopia)": simulate_tritanopia
    }
    
    selected_type = st.selectbox("选择色盲类型", list(color_blind_types.keys()))
    
    uploaded_file = st.file_uploader("上传图片", type=["jpg", "jpeg", "png", "gif"])
    
    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        image_array = np.array(image)
        
        if len(image_array.shape) != 3:
            st.error("请上传一张RGB图像")
            return
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("原始图片")
            st.image(image, use_column_width=True)
        
        simulate_func = color_blind_types[selected_type]
        simulated_array = simulate_func(image_array)
        simulated_image = Image.fromarray(simulated_array)
        
        with col2:
            st.subheader(f"{selected_type}")
            st.image(simulated_image, use_column_width=True)
        
        buf = BytesIO()
        simulated_image.save(buf, format="PNG")
        byte_im = buf.getvalue()
        
        st.download_button(
            label="保存模拟图片",
            data=byte_im,
            file_name="color_blind_simulated.png",
            mime="image/png"
        )

if __name__ == "__main__":
    main()