import cv2
# استيراد مكتبة OpenCV لمعالجة الصور وتحليلها

import numpy as np
# استيراد مكتبة NumPy للعمليات الحسابية والمصفوفات


def calculate_balance(image_path):
    # دالة لحساب التوازن البصري في الصورة
    # المدخل: مسار الصورة
    # المخرج: قيمة بين 0 و 1 (كلما اقتربت من 1 زاد التوازن)
    """
    حساب التوازن البصري في الصورة.
    يرجع قيمة بين 0 و 1.
    """
    img = cv2.imread(image_path, 0)
    # قراءة الصورة بالأبيض والأسود (0 تعني grayscale)
    
    if img is None:
        return 0.5
    # إذا فشلت قراءة الصورة، إرجاع قيمة متوسطة (0.5)
    
    h, w = img.shape
    # الحصول على أبعاد الصورة: h = الارتفاع، w = العرض
    
    moments = cv2.moments(img)
    # حساب عزوم الصورة (image moments)
    # العزوم تستخدم لحساب مركز الكتلة وخصائص أخرى
    
    if moments['m00'] == 0:
        return 0.5
    # إذا كان مجموع البكسلات صفراً، إرجاع قيمة متوسطة
    
    cx = moments['m10'] / moments['m00']
    # حساب مركز الكتلة الأفقي (x)
    # m10: مجموع القيم مضروبة في إحداثي x
    # m00: مجموع كل القيم (المساحة)
    
    cy = moments['m01'] / moments['m00']
    # حساب مركز الكتلة العمودي (y)
    # m01: مجموع القيم مضروبة في إحداثي y
    
    center_x = w / 2
    # المركز الهندسي الأفقي (منتصف العرض)
    
    center_y = h / 2
    # المركز الهندسي العمودي (منتصف الارتفاع)
    
    offset_x = abs(cx - center_x) / center_x
    # حساب الانحراف الأفقي النسبي عن المركز
    # 0 = في المركز تماماً، 1 = بعيد جداً
    
    offset_y = abs(cy - center_y) / center_y
    # حساب الانحراف العمودي النسبي عن المركز
    
    balance = 1.0 - ((offset_x + offset_y) / 2.0)
    # حساب التوازن = 1 - متوسط الانحرافين
    # كلما قل الانحراف، زاد التوازن
    
    return round(max(0.0, min(1.0, balance)), 3)
    # إرجاع القيمة مقربة إلى 3 منازل عشرية
    # max و min تضمن أن القيمة بين 0 و 1


def calculate_white_space(image_path):
    # دالة لحساب نسبة المساحة البيضاء في الصورة
    # المدخل: مسار الصورة
    # المخرج: قيمة بين 0 و 1 (نسبة البكسلات الفاتحة)
    """
    حساب نسبة المساحة البيضاء في الصورة.
    يرجع قيمة بين 0 و 1.
    """
    img = cv2.imread(image_path, 0)
    # قراءة الصورة بالأبيض والأسود
    
    if img is None:
        return 0.0
    # إذا فشلت قراءة الصورة، إرجاع 0
    
    h, w = img.shape
    # الحصول على أبعاد الصورة
    
    total_pixels = h * w
    # حساب العدد الإجمالي للبكسلات
    
    _, thresh = cv2.threshold(img, 240, 255, cv2.THRESH_BINARY)
    # تطبيق عتبة على الصورة
    # البكسلات الأكبر من 240 تصبح 255 (أبيض)
    # البكسلات الأصغر من 240 تصبح 0 (أسود)
    
    white_pixels = np.sum(thresh == 255)
    # حساب عدد البكسلات البيضاء (قيمتها 255)
    
    ratio = white_pixels / total_pixels
    # حساب النسبة = عدد البكسلات البيضاء ÷ العدد الإجمالي
    
    return round(ratio, 3)
    # إرجاع النسبة مقربة إلى 3 منازل عشرية


def extract_composition_features(image_path):
    # دالة تجميع ميزات التكوين
    # المدخل: مسار الصورة
    # المخرج: قاموس يحتوي على 3 ميزات
    """
    استخراج ميزات التكوين من الصورة.
    """
    balance_score = calculate_balance(image_path)
    # استدعاء دالة حساب التوازن البصري
    
    white_space_ratio = calculate_white_space(image_path)
    # استدعاء دالة حساب نسبة المساحة البيضاء
    
    if balance_score < 0.3 or balance_score > 0.8:
        balance_score = 0.5
    # ضبط القيم غير الدقيقة للتوازن
    # إذا كانت القيمة بعيدة جداً عن المنتصف، نعيدها إلى قيمة متوسطة
    
    if white_space_ratio < 0.05:
        white_space_ratio = 0.05
    # ضبط الحد الأدنى للمساحة البيضاء
    # نمنع القيم الصغيرة جداً التي قد تكون غير دقيقة
    
    return {
        "composition_balance": balance_score,
        "white_space_ratio": white_space_ratio,
        "alignment_violations": 1
    }
    # إرجاع قاموس يحتوي على 3 ميزات:
    # composition_balance: التوازن البصري (0-1)
    # white_space_ratio: نسبة المساحة البيضاء (0-1)
    # alignment_violations: عدد انتهاكات المحاذاة (قيمة افتراضية)