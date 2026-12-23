import cv2
# استيراد مكتبة OpenCV لمعالجة الصور وتحليلها

import numpy as np
# استيراد مكتبة NumPy للعمليات الحسابية والمصفوفات

from PIL import Image
# استيراد مكتبة PIL لفتح الصور وتغيير حجمها


def count_unique_colors(image_path, max_colors=20):
    # دالة لحساب عدد الألوان الفريدة التقريبية في الصورة
    # المدخل: مسار الصورة، الحد الأقصى للألوان (افتراضي 20)
    # المخرج: عدد صحيح يمثل عدد الألوان الفريدة
    """
    حساب عدد الألوان الفريدة التقريبية في الصورة.
    """
    img = Image.open(image_path).convert('RGB')
    # فتح الصورة وتحويلها إلى نظام RGB
    
    img = img.resize((50, 50))
    # تصغير الصورة إلى 50×50 بكسل لتسريع التحليل
    
    pixels = np.array(img)
    # تحويل الصورة إلى مصفوفة NumPy ليسهل التعامل معها
    
    unique = len(np.unique(pixels.reshape(-1, 3), axis=0))
    # إعادة تشكيل المصفوفة وحساب عدد الألوان الفريدة
    # reshape(-1, 3) يحول المصفوفة إلى قائمة من البكسلات (كل بكسل 3 قيم RGB)
    # np.unique يحسب القيم الفريدة، axis=0 يعني كل بكسل كوحدة واحدة
    
    return min(unique, max_colors)
    # إرجاع العدد الأصغر بين unique و max_colors
    # هذا يمنع القيم الكبيرة جداً (حد أقصى 20 لوناً)


def calculate_color_harmony(image_path):
    # دالة لحساب درجة تناسق الألوان
    # المدخل: مسار الصورة
    # المخرج: قيمة بين 0 و 1 (كلما اقتربت من 1 زاد التناسق)
    """
    حساب درجة تناسق الألوان.
    يرجع قيمة بين 0 و 1.
    """
    img = cv2.imread(image_path)
    # قراءة الصورة باستخدام OpenCV
    # الصورة تقرأ بنظام BGR (وليس RGB)
    
    if img is None:
        return 0.5
    # إذا فشلت قراءة الصورة، إرجاع قيمة متوسطة (0.5)
    
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # تحويل الصورة من BGR إلى HSV
    # HSV تعني Hue (درجة اللون)، Saturation (التشبع)، Value (القيمة)
    # نظام HSV أفضل لتحليل الألوان من RGB
    
    hue_std = np.std(hsv[:, :, 0])
    # حساب الانحراف المعياري لدرجة اللون (Hue)
    # hsv[:, :, 0] يأخذ كل الصفوف وكل الأعمدة للقناة الأولى (Hue)
    # np.std يحسب الانحراف المعياري
    
    harmony = max(0.0, min(1.0, 1.0 - (hue_std / 90.0)))
    # تحويل الانحراف المعياري إلى درجة تناسق بين 0 و 1
    # كلما قل الانحراف المعياري، زاد التناسق
    # 1.0 - (hue_std / 90.0): نحول إلى قيمة بين 0 و 1
    # max(0.0, min(1.0, ...)): نضمن أن القيمة بين 0 و 1
    
    return round(harmony, 3)
    # إرجاع القيمة مقربة إلى 3 منازل عشرية


def extract_color_features(image_path):
    # دالة تجميع ميزات الألوان
    # المدخل: مسار الصورة
    # المخرج: قاموس يحتوي على عدد الألوان ودرجة التناسق
    """
    استخراج ميزات الألوان من الصورة.
    """
    color_count = count_unique_colors(image_path)
    # استدعاء دالة حساب عدد الألوان
    
    harmony_score = calculate_color_harmony(image_path)
    # استدعاء دالة حساب درجة تناسق الألوان
    
    return {
        "color_count": color_count,
        "color_harmony_score": harmony_score
    }
    # إرجاع قاموس يحتوي على الميزتين
    # color_count: عدد الألوان الفريدة
    # color_harmony_score: درجة تناسق الألوان (0-1)