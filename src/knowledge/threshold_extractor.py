import csv
# استيراد مكتبة csv لقراءة ملفات CSV

import os
# استيراد مكتبة os للتعامل مع مسارات الملفات

def extract_thresholds(csv_path):
    # دالة استخراج العتبات من ملف CSV
    # المدخل: مسار ملف CSV
    # المخرج: قاموس يحتوي على العتبات لكل عمود
    """
    استخراج العتبات من ملف CSV.
    يرجع قاموساً يحتوي على العتبات لكل عمود.
    """
    values = {
        'color_harmony_score': [],
        'composition_balance': [],
        'contrast_level': []
    }
    # قاموس لتخزين القيم لكل عمود
    # كل مفتاح يمثل اسماً لعمود في ملف CSV
    # كل قيمة هي قائمة فارغة ستمتلئ بالقراءات
    
    with open(csv_path, 'r', encoding='utf-8') as file:
        # فتح ملف CSV للقراءة
        # encoding='utf-8' لضمان قراءة النصوص بشكل صحيح
        
        reader = csv.DictReader(file)
        # إنشاء قارئ CSV يقوم بتحويل كل صف إلى قاموس
        # مفاتيح القاموس هي أسماء الأعمدة في الملف
        
        for row in reader:
            # حلقة تمر على كل صف في ملف CSV
            
            for key in values:
                # حلقة تمر على كل عمود نريد استخراجه
                
                if key in row and row[key]:
                    # إذا كان اسم العمود موجوداً في الصف والقيمة غير فارغة
                    
                    try:
                        values[key].append(float(row[key]))
                        # تحويل القيمة إلى رقم عشري وإضافتها إلى القائمة
                    except ValueError:
                        continue
                        # إذا فشل التحويل (قيمة غير رقمية)، نتخطى هذا الصف
    
    thresholds = {}
    # قاموس لتخزين العتبات المستخرجة
    
    for key, data in values.items():
        # حلقة تمر على كل عمود وقائمة القيم الخاصة به
        
        if data:
            # إذا كانت القائمة غير فارغة
            
            data.sort()
            # ترتيب القيم تصاعدياً
            
            n = len(data)
            # عدد القيم في القائمة
            
            thresholds[key] = {
                'min': round(min(data), 2),
                # القيمة الدنيا (أصغر قيمة)
                
                'max': round(max(data), 2),
                # القيمة العليا (أكبر قيمة)
                
                'average': round(sum(data) / n, 2),
                # المتوسط الحسابي: مجموع القيم ÷ عددها
                
                'weak': round(data[int(n * 0.25)], 2),
                # العتبة عند 25%: ربع القيم أقل من هذا الرقم
                # تستخدم لتحديد مستوى "ضعيف"
                
                'acceptable': round(data[int(n * 0.50)], 2),
                # العتبة عند 50%: نصف القيم أقل من هذا الرقم
                # تستخدم لتحديد مستوى "مقبول"
                
                'good': round(data[int(n * 0.75)], 2),
                # العتبة عند 75%: ثلاثة أرباع القيم أقل من هذا الرقم
                # تستخدم لتحديد مستوى "جيد"
                
                'excellent': round(data[int(n * 0.90)], 2)
                # العتبة عند 90%: 90% من القيم أقل من هذا الرقم
                # تستخدم لتحديد مستوى "ممتاز"
            }
    
    return thresholds
    # إرجاع قاموس العتبات


def print_thresholds(thresholds):
    # دالة لطباعة العتبات بشكل منسق
    # تستخدم لعرض النتائج في Terminal
    """طباعة العتبات بشكل منسق."""
    print("=" * 60)
    print("العتبات المستخرجة من الداتا سيت")
    print("=" * 60)
    print()
    
    names = {
        'color_harmony_score': 'تناسق الألوان',
        'composition_balance': 'التوازن البصري',
        'contrast_level': 'التباين'
    }
    # قاموس لترجمة أسماء الأعمدة إلى العربية
    
    for key, data in thresholds.items():
        # حلقة تمر على كل عمود وعتباته
        
        print(f"{names.get(key, key)}:")
        # طباعة اسم العمود بالعربية
        
        print(f"  المدى: {data['min']} - {data['max']}")
        # طباعة المدى (أقل قيمة - أعلى قيمة)
        
        print(f"  المتوسط: {data['average']}")
        # طباعة المتوسط الحسابي
        
        print(f"  العتبات: ضعيف < {data['weak']} | مقبول < {data['acceptable']} | جيد < {data['good']} | ممتاز >= {data['good']}")
        # طباعة العتبات الأربعة مع تصنيفاتها
        
        print()
        # سطر فارغ بين كل عمود


if __name__ == "__main__":
    # هذا الجزء ينفذ فقط عند تشغيل الملف مباشرة
    # لا ينفذ عند استيراد الملف في rules.py
    
    csv_path = os.path.join(
        os.path.dirname(__file__),
        '..', '..', 'examples', 'fine_art_aesthetic_dataset.csv'
    )
    # بناء مسار ملف CSV
    # os.path.dirname(__file__): مجلد knowledge/
    # '..', '..': الرجوع لمجلدين (إلى جذر المشروع)
    # ثم الدخول إلى examples/fine_art_aesthetic_dataset.csv
    
    thresholds = extract_thresholds(csv_path)
    # استدعاء دالة استخراج العتبات
    
    print_thresholds(thresholds)
    # طباعة العتبات في Terminal