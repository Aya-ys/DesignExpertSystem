# -*- coding: utf-8 -*-
# تحديد ترميز الملف كـ UTF-8 لدعم اللغة العربية

import sys
import os
import tempfile
import base64
from PIL import Image
# استيراد المكتبات اللازمة
# sys, os: للتعامل مع المسارات والنظام
# tempfile: لإنشاء ملفات مؤقتة
# base64: لتحويل الصورة إلى نص
# PIL: لفتح الصور ومعالجتها

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
# إضافة مجلد src إلى مسار البحث عن الوحدات

import streamlit as st
# استيراد مكتبة Streamlit لبناء واجهة الويب

from evaluation.analyzer import evaluate_design
# استيراد دالة التقييم من مجلد evaluation

from guidance.assistant import GuidanceAssistant
# استيراد كلاس المساعد من مجلد guidance

st.set_page_config(
    # إعدادات الصفحة
    page_title="نظام خبير للتصميم الجرافيكي",
    # عنوان الصفحة في المتصفح
    page_icon="🎨",
    # أيقونة الصفحة
    layout="wide"
    # عرض الصفحة كامل
)

with open("1.jpg", "rb") as img_file:
    img_base64 = base64.b64encode(img_file.read()).decode()
# فتح صورة الخلفية وتحويلها إلى base64
# هذا يجعل الصورة مدمجة في الكود

st.markdown(f"""
<style>
    .stApp {{
        background: linear-gradient(rgba(10, 10, 30, 0.85), rgba(10, 10, 30, 0.85)), url('data:image/jpeg;base64,{img_base64}') center/cover no-repeat fixed !important;
    }}
</style>
""", unsafe_allow_html=True)
# حقن CSS لتطبيق صورة الخلفية على التطبيق
# linear-gradient: طبقة شفافة داكنة فوق الصورة
# url: الصورة المحولة إلى base64

st.markdown("""
<style>
    * {{
        color: #ffffff !important;
    }}
    /* جميع النصوص باللون الأبيض */
    
    .stButton > button {{
        background-color: #1a1a4e !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 10px !important;
    }}
    /* تنسيق الأزرار: كحلي، نص أبيض، بدون إطار، زوايا دائرية */
    
    .stButton > button:hover {{
        background-color: #2a2a6e !important;
    }}
    /* عند تمرير الماوس: كحلي فاتح */
    
    .stMarkdown, .stSelectbox, .stButton, .stFileUploader {{
        background-color: rgba(22, 33, 62, 0.7) !important;
        border-radius: 15px !important;
    }}
    /* تنسيق الحاويات: كحلي شفاف، زوايا دائرية */
    
    [data-testid="stSidebar"] {{
        background-color: transparent !important;
        backdrop-filter: blur(20px) !important;
    }}
    /* القائمة الجانبية: شفافة مع تأثير زجاجي */
    
    [data-testid="stSidebar"] * {{
        color: #ffffff !important;
    }}
    /* جميع نصوص القائمة الجانبية باللون الأبيض */
    
    h1, h2, h3 {{
        color: #ffffff !important;
    }}
    /* العناوين باللون الأبيض */
    
    .stFileUploader {{
        border: 2px dashed #e94560 !important;
    }}
    /* منطقة رفع الملفات: إطار متقطع وردي */
</style>
""", unsafe_allow_html=True)
# حقن CSS لتنسيق الواجهة

st.title("نظام خبير لإرشادات وتقييم جودة التصاميم الجرافيكية")
# عنوان التطبيق الرئيسي

st.markdown("Expert System for Design Guidance & Quality Evaluation")
# عنوان فرعي بالإنجليزية

menu = st.sidebar.radio(
    # قائمة جانبية من نوع radio button
    "اختر الخدمة:",
    # عنوان القائمة
    ["ارشادات التصميم", "تقييم الجودة", "عن النظام"],
    # الخيارات الثلاثة
    index=0
    # الخيار الافتراضي: ارشادات التصميم
)

if menu == "ارشادات التصميم":
    # إذا اختار المستخدم "ارشادات التصميم"
    
    st.header("احصل على إرشادات مخصصة لتصميمك")
    # عنوان فرعي
    
    col1, col2, col3 = st.columns(3)
    # تقسيم الصفحة إلى 3 أعمدة
    
    with col1:
        design_type = st.selectbox(
            "نوع التصميم",
            ["بوستر", "منشور سوشيال ميديا", "بطاقة عمل", "شعار"]
        )
        # العمود 1: اختيار نوع التصميم
    
    with col2:
        industry = st.selectbox(
            "المجال",
            ["مطاعم", "تقنية", "أزياء", "طبي"]
        )
        # العمود 2: اختيار المجال
    
    with col3:
        style = st.selectbox(
            "الاسلوب المفضل",
            ["عصري", "كلاسيكي", "بسيط", "جريء"]
        )
        # العمود 3: اختيار الأسلوب
    
    if st.button("احصل على الارشادات", type="primary", use_container_width=True):
        # زر "احصل على الارشادات"
        
        assistant = GuidanceAssistant()
        # إنشاء كائن من GuidanceAssistant
        
        answers = {
            "ما نوع التصميم؟": design_type,
            "ما المجال؟": industry,
            "ما الأسلوب المفضل؟": style
        }
        # بناء قاموس الإجابات
        
        advice = assistant.provide_advice(answers)
        # الحصول على التوصيات
        
        st.success("تم تجهيز التوصيات!")
        # رسالة نجاح
        
        st.markdown("التوصيات النهائية:")
        st.info(advice)
        # عرض التوصيات

elif menu == "تقييم الجودة":
    # إذا اختار المستخدم "تقييم الجودة"
    
    st.header("تقييم جودة تصميم موجود")
    # عنوان فرعي
    
    uploaded_file = st.file_uploader(
        # مكون رفع الصور
        "ارفع صورة التصميم",
        type=["jpg", "jpeg", "png"],
        help="يدعم الصور بصيغة JPG او PNG"
    )
    
    if uploaded_file is not None:
        # إذا تم رفع صورة
        
        image = Image.open(uploaded_file)
        # فتح الصورة
        
        col_img, col_info = st.columns([1, 1])
        # تقسيم الصفحة إلى عمودين متساويين
        
        with col_img:
            st.image(image, caption="الصورة المرفوعة", use_container_width=True)
        # عرض الصورة المرفوعة في العمود الأول
        
        if st.button("تقييم التصميم", type="primary", use_container_width=True):
            # زر "تقييم التصميم"
            
            with st.spinner("جاري تحليل الصورة..."):
                # عرض مؤشر تحميل
                
                with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp:
                    image.save(tmp.name)
                    tmp_path = tmp.name
                # حفظ الصورة مؤقتاً لتحليلها
                
                try:
                    result = evaluate_design(tmp_path)
                    # استدعاء دالة التقييم
                    
                    os.unlink(tmp_path)
                    # حذف الملف المؤقت
                    
                    features = result.get('features', {})
                    final_score = result.get('final_score', 0)
                    details = result.get('details', [])
                    # استخراج الميزات والدرجة والتفاصيل
                    
                    with col_info:
                        # عرض النتائج في العمود الثاني
                        
                        st.markdown("النتيجة النهائية")
                        
                        if final_score >= 85:
                            color = "#4CAF50"
                            grade = "ممتاز"
                        elif final_score >= 70:
                            color = "#2196F3"
                            grade = "جيد"
                        elif final_score >= 50:
                            color = "#FF9800"
                            grade = "مقبول"
                        else:
                            color = "#F44336"
                            grade = "ضعيف"
                        # تحديد لون وتصنيف الدرجة
                        
                        st.markdown(f"""
                        <div style="text-align:center;">
                            <h1 style="color:{color};font-size:60px;">{final_score}</h1>
                            <p style="font-size:20px;color:#ffffff;">من 100</p>
                            <p style="font-size:24px;color:#ffffff;">{grade}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        # عرض الدرجة بشكل دائري ملون
                    
                    st.markdown("الميزات المستخرجة من الصورة")
                    
                    col_f1, col_f2, col_f3, col_f4 = st.columns(4)
                    # 4 أعمدة للميزات
                    
                    with col_f1:
                        contrast = features.get('contrast_level', 0)
                        st.metric("التباين", f"{contrast:.2f}")
                    # عرض التباين
                    
                    with col_f2:
                        harmony = features.get('color_harmony_score', 0)
                        st.metric("تناسق الالوان", f"{harmony:.2f}")
                    # عرض تناسق الألوان
                    
                    with col_f3:
                        balance = features.get('composition_balance', 0)
                        st.metric("التوازن البصري", f"{balance:.2f}")
                    # عرض التوازن البصري
                    
                    with col_f4:
                        white = features.get('white_space_ratio', 0)
                        st.metric("المساحة البيضاء", f"{white:.0%}")
                    # عرض المساحة البيضاء
                    
                    st.markdown("تفاصيل التقييم")
                    
                    if details:
                        for item in details:
                            eval_text = item.get('evaluation', '')
                            message = item.get('message', '')
                            
                            if eval_text == "ممتاز":
                                st.success(f"{message}")
                            elif eval_text == "جيد":
                                st.info(f"{message}")
                            elif eval_text == "مقبول":
                                st.warning(f"{message}")
                            else:
                                st.error(f"{message}")
                        # عرض كل تعليق بلون مناسب
                    else:
                        st.success("لا توجد ملاحظات. التصميم يبدو ممتازا!")
                        # إذا لم تكن هناك ملاحظات
                    
                except Exception as e:
                    st.error(f"حدث خطأ: {str(e)}")
                    # عرض رسالة خطأ
                    if os.path.exists(tmp_path):
                        os.unlink(tmp_path)
                    # حذف الملف المؤقت إذا كان موجوداً

elif menu == "عن النظام":
    # إذا اختار المستخدم "عن النظام"
    
    st.header("عن النظام")
    
    col1, col2 = st.columns(2)
    # تقسيم الصفحة إلى عمودين
    
    with col1:
        st.markdown("""
        ### مكونات النظام
        
        **المكونات الأربعة الرئيسية:**
        - Dataset: Fine Art Color & Composition
        - Inference Engine: 25 قاعدة
        - Working Memory: features
        - User Interface: Streamlit
        
        **مبادئ التصميم:**
        - التباين (Contrast)
        - التكرار (Repetition)
        - المحاذاة (Alignment)
        - القرب (Proximity)
        """)
        # عرض مكونات النظام
    
    with col2:
        st.markdown("""
        ### قاعدة المعرفة
        
        **6 مجموعات من القواعد:**
        - الألوان: 4 قواعد
        - التوازن: 4 قواعد
        - التباين: 4 قواعد
        - الطباعة: 6 قواعد
        - المساحة البيضاء: 4 قواعد
        - C.R.A.P.: 3 قواعد
        
        **المجموع: 25 قاعدة**
        """)
        # عرض قاعدة المعرفة
    
    st.markdown("---")
    st.markdown("""
    ### عن المشروع
    
    نظام خبير لإرشادات تصميم وتقييم جودة التصاميم الجرافيكية.
    تم تطويره باستخدام Python و Streamlit.
    يعتمد على مبادئ التصميم الجرافيكي ومعايير الجودة العالمية.
    """)
    # وصف المشروع

st.markdown(
    "<p style='text-align:center;color:gray;'>"
    "Expert System for Design Guidance & Quality Evaluation"
    "</p>",
    unsafe_allow_html=True
)
# تذييل الصفحة في المنتصف بلون رمادي