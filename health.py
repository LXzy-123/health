import streamlit as st
import pandas as pd

st.set_page_config(page_title="健康饮食管家", page_icon="🍎", layout="wide")
st.title("🍎 个人健康饮食与热量计算器")
st.write("记录你的一日三餐，实时监控热量与三大营养素摄入。")

# 1. 建立一个常见食物热量库（每100克的数据）
food_db = {
    "米饭": {"热量": 116, "蛋白质": 2.6, "脂肪": 0.3, "碳水": 25.9},
    "鸡胸肉": {"热量": 133, "蛋白质": 24.6, "脂肪": 2.5, "碳水": 0.0},
    "全麦面包": {"热量": 246, "蛋白质": 9.0, "脂肪": 3.3, "碳水": 46.0},
    "牛奶": {"热量": 54, "蛋白质": 3.0, "脂肪": 3.2, "碳水": 3.4},
    "苹果": {"热量": 53, "蛋白质": 0.4, "脂肪": 0.2, "碳水": 13.7},
    "鸡蛋": {"热量": 144, "蛋白质": 13.3, "脂肪": 8.8, "碳水": 2.8},
    "可乐": {"热量": 43, "蛋白质": 0.0, "脂肪": 0.0, "碳水": 10.6}
}

# 侧边栏：输入目标
st.sidebar.header("🎯 设定今日目标")
target_cal = st.sidebar.number_input("目标热量 (kcal):", value=2000)

# 主界面：选择食物和重量
st.subheader("🍽️ 添加你吃过的食物")
selected_foods = st.multiselect("请选择食物（可多选）：", list(food_db.keys()))

# 记录总数据
total_cal, total_pro, total_fat, total_carb = 0, 0, 0, 0
chart_data = []

if selected_foods:
    st.write("---")
    for food in selected_foods:
        # 让用户输入吃的克数
        grams = st.number_input(f"你吃了多少克【{food}】？", min_value=1, value=100, step=10, key=food)
        
        # 计算实际摄入量
        cal = food_db[food]["热量"] * (grams / 100)
        pro = food_db[food]["蛋白质"] * (grams / 100)
        fat = food_db[food]["脂肪"] * (grams / 100)
        carb = food_db[food]["碳水"] * (grams / 100)
        
        total_cal += cal
        total_pro += pro
        total_fat += fat
        total_carb += carb
        chart_data.append({"营养素": food, "克数": grams})

# 底部展示结果
st.write("---")
st.subheader("📊 今日营养摄入报告")

# 使用三列卡片展示数据
col1, col2, col3, col4 = st.columns(4)
col1.metric("总热量", f"{total_cal:.0f} kcal", f"目标: {target_cal}")
col2.metric("蛋白质", f"{total_pro:.1f} g")
col3.metric("脂肪", f"{total_fat:.1f} g")
col4.metric("碳水", f"{total_carb:.1f} g")

# 进度条判断
if total_cal > target_cal:
    st.error("⚠️ 警告：今日热量已超标！建议晚上去操场跑两圈。")
elif total_cal > target_cal * 0.8:
    st.warning("⚡ 提示：热量即将达标，注意控制饮食哦。")
elif total_cal > 0:
    st.success("✅ 很棒！热量摄入在健康范围内。")

# 画饼图展示营养素比例
if total_cal > 0:
    st.write("### 三大营养素热量占比")
    # 1g蛋白质=4kcal, 1g脂肪=9kcal, 1g碳水=4kcal
    pie_data = pd.DataFrame({
        "营养素": ["蛋白质", "脂肪", "碳水"],
        "热量 (kcal)": [total_pro*4, total_fat*9, total_carb*4]
    })
    st.bar_chart(pie_data, x="营养素", y="热量 (kcal)", color="营养素")
