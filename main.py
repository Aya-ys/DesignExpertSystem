# -*- coding: utf-8 -*-
# تحديد ترميز الملف كـ UTF-8 لدعم اللغة العربية

import sys
import os
# استيراد مكتبتي sys و os للتعامل مع مسارات الملفات والنظام

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
# إضافة مجلد src إلى مسار البحث عن الوحدات
# هذا يسمح باستيراد الوحدات من داخل مجلد src/
from src.inference_engine.engine import InferenceEngine
from src.guidance.assistant import GuidanceAssistant
from src.evaluation.analyzer import evaluate_design
from src.utils.report import generate_report


def clear_screen():
    # دالة مسح الشاشة
    """مسح الشاشة"""
    os.system('cls' if os.name == 'nt' else 'clear')
    # إذا كان النظام Windows: استخدم cls
    # إذا كان النظام Linux/Mac: استخدم clear


def show_banner():
    # دالة عرض شعار النظام
    """عرض الشعار"""
    print("=" * 55)
    # خط فاصل (55 علامة =)
    print("  نظام خبير لإرشادات وتقييم جودة التصاميم الجرافيكية")
    # اسم النظام بالعربية
    print("  Expert System for Design Guidance & Quality Evaluation")
    # اسم النظام بالإنجليزية
    print("=" * 55)
    # خط فاصل


def menu_evaluation():
    # دالة مسار تقييم صورة
    """مسار تقييم صورة"""
    clear_screen()
    # مسح الشاشة
    show_banner()
    # عرض الشعار
    print("\nمسار تقييم التصميم")
    # عنوان المسار
    print("-" * 55)
    # خط فاصل
    
    image_path = input("أدخل مسار الصورة: ").strip()
    # طلب مسار الصورة من المستخدم
    # strip(): إزالة المسافات الزائدة
    
    if not os.path.exists(image_path):
        # إذا كان الملف غير موجود
        print("\nالملف غير موجود. تأكد من المسار.")
        # رسالة خطأ
        input("\nاضغط Enter للعودة...")
        # انتظار المستخدم
        return
        # العودة إلى القائمة الرئيسية
    
    print("\nجاري تحليل الصورة...")
    # رسالة انتظار
    
    try:
        # محاولة تنفيذ التقييم
        result = evaluate_design(image_path)
        # استدعاء دالة التقييم
        report = generate_report(result)
        # تحويل النتيجة إلى تقرير نصي
        print(report)
        # طباعة التقرير
    except Exception as e:
        # إذا حدث خطأ
        print(f"\nحدث خطأ: {e}")
        # طباعة رسالة الخطأ
    
    input("\nاضغط Enter للعودة...")
    # انتظار المستخدم قبل العودة


def menu_guidance():
    # دالة مسار الإرشادات
    """مسار الإرشادات"""
    clear_screen()
    # مسح الشاشة
    show_banner()
    # عرض الشعار
    print("\nمسار إرشادات التصميم")
    # عنوان المسار
    print("-" * 55)
    # خط فاصل
    
    assistant = GuidanceAssistant()
    # إنشاء كائن من GuidanceAssistant
    
    answers = assistant.ask_questions()
    # طرح الأسئلة وجمع الإجابات
    
    advice = assistant.provide_advice(answers)
    # الحصول على التوصيات
    
    print("\n" + "=" * 55)
    print("التوصيات النهائية:")
    print("=" * 55)
    print(advice)
    # طباعة التوصيات
    
    input("\nاضغط Enter للعودة...")
    # انتظار المستخدم


def menu_about():
    # دالة صفحة عن النظام
    """صفحة عن النظام"""
    clear_screen()
    # مسح الشاشة
    show_banner()
    # عرض الشعار
    print("\nعن النظام")
    # عنوان الصفحة
    print("-" * 55)
    # خط فاصل
    print("نظام خبير لإرشادات وتقييم جودة التصاميم الجرافيكية")
    print()
    print("المكونات الرئيسية:")
    print("  - Dataset: Fine Art Color & Composition")
    print("  - Inference Engine: 25 قاعدة (إذا-فإن)")
    print("  - Working Memory: متغير features")
    print("  - User Interface: Streamlit + CLI")
    print()
    print("قاعدة المعرفة:")
    print("  - 6 مبادئ تصميم أساسية")
    print("  - 25 قاعدة موزعة على 6 مجموعات")
    print("  - مستويات التقييم: ضعيف، مقبول، جيد، ممتاز")
    print()
    print("المسارات:")
    print("  - تقييم جودة تصميم موجود")
    print("  - الحصول على إرشادات لتصميم جديد")
    # عرض معلومات عن النظام
    
    input("\nاضغط Enter للعودة...")
    # انتظار المستخدم


def main():
    # الدالة الرئيسية - القائمة الرئيسية
    """القائمة الرئيسية"""
    while True:
        # حلقة لا نهائية (تتوقف عند اختيار خروج)
        clear_screen()
        # مسح الشاشة
        show_banner()
        # عرض الشعار
        print("\n" + "-" * 55)
        print("1. تقييم تصميم موجود")
        print("2. الحصول على إرشادات لتصميم جديد")
        print("3. عن النظام")
        print("4. خروج")
        print("-" * 55)
        # عرض القائمة
        
        choice = input("\nاختر (1-4): ").strip()
        # قراءة اختيار المستخدم
        
        if choice == '1':
            menu_evaluation()
            # استدعاء مسار التقييم
        elif choice == '2':
            menu_guidance()
            # استدعاء مسار الإرشادات
        elif choice == '3':
            menu_about()
            # استدعاء صفحة عن النظام
        elif choice == '4':
            print("\nشكراً لاستخدام النظام. مع السلامة!")
            # رسالة وداع
            break
            # كسر الحلقة وإنهاء البرنامج
        else:
            print("\nاختيار غير صحيح. حاول مرة أخرى.")
            # رسالة خطأ
            input("اضغط Enter للمتابعة...")
            # انتظار المستخدم


if __name__ == "__main__":
    # نقطة بداية البرنامج
    # هذا السطر ينفذ فقط عند تشغيل الملف مباشرة
    # لا ينفذ عند استيراد الملف
    main()
    # استدعاء الدالة الرئيسية