

def generate_report(result):
    # دالة إنشاء تقرير نصي من نتيجة التقييم
    # المدخل: result (قاموس يحتوي على final_score و details و features)
    # المخرج: نص منسق جاهز للعرض
    """
    إنشاء تقرير نصي من نتيجة التقييم.
    """
    features = result.get('features', {})
    # استخراج الميزات من النتيجة
    # إذا لم توجد features، استخدم قاموساً فارغاً
    
    final_score = result.get('final_score', 0)
    # استخراج الدرجة النهائية من النتيجة
    # إذا لم توجد، استخدم 0
    
    details = result.get('details', [])
    # استخراج قائمة التفاصيل من النتيجة
    # إذا لم توجد، استخدم قائمة فارغة
    
    if final_score >= 85:
        grade = "ممتاز"
        emoji = "🌟"
    # إذا كانت الدرجة 85 أو أكثر: التصنيف "ممتاز"
    elif final_score >= 70:
        grade = "جيد"
        emoji = "👍"
    # إذا كانت الدرجة بين 70 و 84: التصنيف "جيد"
    elif final_score >= 50:
        grade = "مقبول"
        emoji = "⚠️"
    # إذا كانت الدرجة بين 50 و 69: التصنيف "مقبول"
    else:
        grade = "ضعيف"
        emoji = "🔴"
    # إذا كانت الدرجة أقل من 50: التصنيف "ضعيف"
    
    report = "\n"
    # بدء التقرير بسطر فارغ
    
    report += "=" * 55 + "\n"
    # إضافة خط فاصل (55 علامة =)
    
    report += "               تقرير تقييم جودة التصميم\n"
    # إضافة عنوان التقرير (في المنتصف)
    
    report += "=" * 55 + "\n"
    # إضافة خط فاصل أسفل العنوان
    
    report += "\n"
    # سطر فارغ
    
    report += "📊 الميزات المستخرجة من الصورة:\n"
    # عنوان قسم الميزات
    
    report += "-" * 40 + "\n"
    # خط فاصل صغير (40 علامة -)
    
    if 'contrast_level' in features:
        report += f"   • مستوى التباين: {features['contrast_level']:.3f}\n"
    # إذا كانت ميزة التباين موجودة، أضفها إلى التقرير
    # {features['contrast_level']:.3f}: عرض القيمة بثلاث منازل عشرية
    
    if 'color_harmony_score' in features:
        report += f"   • تناسق الألوان: {features['color_harmony_score']:.3f}\n"
    # إذا كانت ميزة تناسق الألوان موجودة، أضفها إلى التقرير
    
    if 'composition_balance' in features:
        report += f"   • التوازن البصري: {features['composition_balance']:.3f}\n"
    # إذا كانت ميزة التوازن البصري موجودة، أضفها إلى التقرير
    
    if 'white_space_ratio' in features:
        report += f"   • المساحة البيضاء: {features['white_space_ratio']:.1%}\n"
    # إذا كانت ميزة المساحة البيضاء موجودة، أضفها إلى التقرير
    # {features['white_space_ratio']:.1%}: عرض كنسبة مئوية برقم عشري واحد
    
    if 'color_count' in features:
        report += f"   • عدد الألوان: {features['color_count']}\n"
    # إذا كانت ميزة عدد الألوان موجودة، أضفها إلى التقرير
    
    report += "\n"
    # سطر فارغ
    
    report += "=" * 55 + "\n"
    # خط فاصل
    
    report += f"  {emoji}  النتيجة النهائية: {final_score} / 100  ({grade})\n"
    # عرض الدرجة النهائية مع الإيموجي والتصنيف
    
    report += "=" * 55 + "\n"
    # خط فاصل
    
    report += "\n"
    # سطر فارغ
    
    if details:
        # إذا كانت قائمة التفاصيل غير فارغة
        report += "📋 تفاصيل التقييم:\n"
        # عنوان قسم التفاصيل
        
        report += "-" * 40 + "\n"
        # خط فاصل صغير
        
        for item in details:
            # حلقة تمر على كل عنصر في قائمة التفاصيل
            report += f"  • [{item['evaluation']}] {item['message']}\n"
            # إضافة التقييم والرسالة
            # [ممتاز] رسالة...
    else:
        report += "✅ لا توجد ملاحظات. التصميم ممتاز!\n"
        # إذا لم تكن هناك تفاصيل (جميع القواعد اجتازت)
    
    report += "\n" + "=" * 55 + "\n"
    # إضافة سطر فارغ وخط فاصل في نهاية التقرير
    
    return report
    # إرجاع التقرير النصي كاملاً