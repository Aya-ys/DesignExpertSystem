import sys
import os
# استيراد مكتبتي sys و os للتعامل مع مسارات الملفات والنظام

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
# إضافة المجلد الأب (src/) إلى مسار البحث عن الوحدات
# هذا يسمح باستيراد الوحدات الشقيقة مثل image_analyzer و inference_engine

from image_analyzer.contrast import extract_contrast_features
# استيراد دالة استخراج ميزات التباين من ملف contrast.py

from image_analyzer.color import extract_color_features
# استيراد دالة استخراج ميزات الألوان من ملف color.py

from image_analyzer.composition import extract_composition_features
# استيراد دالة استخراج ميزات التكوين من ملف composition.py

from inference_engine.engine import InferenceEngine
# استيراد كلاس InferenceEngine (محرك الاستدلال) من ملف engine.py
# هذا المحرك هو المسؤول عن تطبيق القواعد الـ 25


def evaluate_design(image_path):
    """
    تقييم تصميم موجود.
    يأخذ مسار الصورة كمدخل، يرجع تقييماً كاملاً.
    """
    features = {}
    # إنشاء قاموس فارغ باسم features
    # هذا هو ذاكرة العمل (Working Memory) التي تخزن الميزات المستخرجة من الصورة مؤقتاً
    
    features.update(extract_contrast_features(image_path))
    # استدعاء دالة استخراج التباين وإضافة نتيجتها إلى قاموس features
    # القيمة المستخرجة: contrast_level
    
    features.update(extract_color_features(image_path))
    # استدعاء دالة استخراج الألوان وإضافة نتيجتها إلى قاموس features
    # القيم المستخرجة: color_count و color_harmony_score
    
    features.update(extract_composition_features(image_path))
    # استدعاء دالة استخراج التكوين وإضافة نتيجتها إلى قاموس features
    # القيم المستخرجة: composition_balance و white_space_ratio و alignment_violations
    
    engine = InferenceEngine()
    # إنشاء كائن جديد من كلاس InferenceEngine
    # هذا الكائن يحمل جميع القواعد الـ 25 من ملف rules.py
    
    result = engine.evaluate(features)
    # استدعاء دالة evaluate من محرك الاستدلال وتمرير قاموس features لها
    # المحرك يطبق القواعد على الميزات ويرجع النتيجة (الدرجة والتفاصيل)
    
    result['features'] = features
    # إضافة الميزات المستخرجة إلى قاموس النتيجة
    # هذا يجعل التقرير النهائي يحتوي على كل من الدرجة والميزات التي تم تحليلها
    
    return result
    # إرجاع التقرير الكامل الذي يحتوي على:
    # - final_score: الدرجة النهائية من 100
    # - details: تفاصيل كل قاعدة طبقت
    # - features: الميزات المستخرجة من الصورة