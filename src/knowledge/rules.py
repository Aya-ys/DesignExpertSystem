import os
# استيراد مكتبة os للتعامل مع مسارات الملفات

from .threshold_extractor import extract_thresholds
# استيراد دالة extract_thresholds من ملف threshold_extractor.py
# النقطة (.) تعني أن الملف في نفس المجلد الحالي (knowledge/)

csv_path = os.path.join(
    os.path.dirname(__file__),
    '..', '..', 'examples', 'fine_art_aesthetic_dataset.csv'
)
# بناء مسار ملف CSV
# os.path.dirname(__file__): مجلد knowledge/
# '..', '..': الرجوع لمجلدين (إلى جذر المشروع)
# ثم الدخول إلى examples/fine_art_aesthetic_dataset.csv

thresholds = extract_thresholds(csv_path)
# استدعاء دالة استخراج العتبات وتمرير مسار CSV لها
# النتيجة: قاموس يحتوي على العتبات لكل عمود

c = thresholds.get('color_harmony_score', {})
# استخراج عتبات تناسق الألوان من القاموس
# c أصبحت قاموساً يحتوي على: weak, acceptable, good, excellent

b = thresholds.get('composition_balance', {})
# استخراج عتبات التوازن البصري من القاموس
# b أصبحت قاموساً يحتوي على: weak, acceptable, good, excellent

t = thresholds.get('contrast_level', {})
# استخراج عتبات التباين من القاموس
# t أصبحت قاموساً يحتوي على: weak, acceptable, good, excellent

COLOR_RULES = [
    # المجموعة 1: قواعد تناسق الألوان (4 قواعد)
    {
        "id": "COLOR_001",
        # معرف فريد للقاعدة
        "condition": lambda f: f.get('color_harmony_score', 0.5) >= c.get('good', 0.86),
        # شرط القاعدة: إذا كانت درجة تناسق الألوان أكبر من أو تساوي عتبة "جيد"
        # f: قاموس features القادم من analyzer.py
        # f.get('color_harmony_score', 0.5): استخراج قيمة تناسق الألوان، القيمة الافتراضية 0.5
        # c.get('good', 0.86): استخراج عتبة "جيد" من الداتا سيت، الافتراضي 0.86
        "result": {
            "ar": "ممتاز", "score": 25,
            # التصنيف بالعربي: ممتاز، الدرجة: 25 (إضافة 0 لأن 25 محايدة)
            "message": "تناسق ألوان احترافي. الألوان متناغمة بشكل ممتاز."
            # رسالة توضيحية للمستخدم
        }
    },
    {
        "id": "COLOR_002",
        # معرف فريد للقاعدة
        "condition": lambda f: c.get('acceptable', 0.71) <= f.get('color_harmony_score', 0.5) < c.get('good', 0.86),
        # شرط القاعدة: إذا كانت القيمة بين عتبة "مقبول" و"جيد"
        # c.get('acceptable', 0.71): عتبة مقبول، الافتراضي 0.71
        "result": {
            "ar": "جيد", "score": 20,
            # التصنيف بالعربي: جيد، الدرجة: 20 (خصم 5 لأن 25 محايدة)
            "message": "تناسق ألوان جيد. الألوان متناغمة ومقبولة."
        }
    },
    {
        "id": "COLOR_003",
        # معرف فريد للقاعدة
        "condition": lambda f: c.get('weak', 0.46) <= f.get('color_harmony_score', 0.5) < c.get('acceptable', 0.71),
        # شرط القاعدة: إذا كانت القيمة بين عتبة "ضعيف" و"مقبول"
        # c.get('weak', 0.46): عتبة ضعيف، الافتراضي 0.46
        "result": {
            "ar": "مقبول", "score": 12,
            # التصنيف بالعربي: مقبول، الدرجة: 12 (خصم 13)
            "message": "تناسق الألوان مقبول لكن يمكن تحسينه."
        }
    },
    {
        "id": "COLOR_004",
        # معرف فريد للقاعدة
        "condition": lambda f: f.get('color_harmony_score', 0.5) < c.get('weak', 0.46),
        # شرط القاعدة: إذا كانت القيمة أقل من عتبة "ضعيف"
        "result": {
            "ar": "ضعيف", "score": 8,
            # التصنيف بالعربي: ضعيف، الدرجة: 8 (خصم 17)
            "message": "الألوان غير متناسقة. استخدم دولاب الألوان."
        }
    }
]

COMPOSITION_RULES = [
    # المجموعة 2: قواعد التوازن البصري (4 قواعد)
    # نفس هيكل COLOR_RULES لكن باستخدام b (عتبات التوازن)
    {
        "id": "COMP_001",
        "condition": lambda f: f.get('composition_balance', 0.5) >= b.get('good', 0.86),
        # إذا كان التوازن أكبر من أو يساوي عتبة "جيد"
        "result": {
            "ar": "ممتاز", "score": 25,
            "message": "توازن بصري ممتاز. العناصر موزعة باحترافية."
        }
    },
    {
        "id": "COMP_002",
        "condition": lambda f: b.get('acceptable', 0.66) <= f.get('composition_balance', 0.5) < b.get('good', 0.86),
        # إذا كان التوازن بين عتبة "مقبول" و"جيد"
        "result": {
            "ar": "جيد", "score": 20,
            "message": "توازن بصري جيد. التوزيع مقبول ومريح للعين."
        }
    },
    {
        "id": "COMP_003",
        "condition": lambda f: b.get('weak', 0.41) <= f.get('composition_balance', 0.5) < b.get('acceptable', 0.66),
        # إذا كان التوازن بين عتبة "ضعيف" و"مقبول"
        "result": {
            "ar": "مقبول", "score": 12,
            "message": "التوازن البصري مقبول. يمكن إعادة توزيع بعض العناصر."
        }
    },
    {
        "id": "COMP_004",
        "condition": lambda f: f.get('composition_balance', 0.5) < b.get('weak', 0.41),
        # إذا كان التوازن أقل من عتبة "ضعيف"
        "result": {
            "ar": "ضعيف", "score": 8,
            "message": "التصميم غير متوازن. العناصر متجمعة في جهة واحدة."
        }
    }
]

CONTRAST_RULES = [
    # المجموعة 3: قواعد التباين (4 قواعد)
    # نفس الهيكل لكن باستخدام t (عتبات التباين)
    {
        "id": "CONTRAST_001",
        "condition": lambda f: f.get('contrast_level', 0.5) >= t.get('good', 0.81),
        # إذا كان التباين أكبر من أو يساوي عتبة "جيد"
        "result": {
            "ar": "ممتاز", "score": 25,
            "message": "تباين ممتاز. العناصر واضحة والتفاصيل حادة."
        }
    },
    {
        "id": "CONTRAST_002",
        "condition": lambda f: t.get('acceptable', 0.61) <= f.get('contrast_level', 0.5) < t.get('good', 0.81),
        # إذا كان التباين بين عتبة "مقبول" و"جيد"
        "result": {
            "ar": "جيد", "score": 20,
            "message": "تباين جيد. التصميم واضح ومناسب."
        }
    },
    {
        "id": "CONTRAST_003",
        "condition": lambda f: t.get('weak', 0.41) <= f.get('contrast_level', 0.5) < t.get('acceptable', 0.61),
        # إذا كان التباين بين عتبة "ضعيف" و"مقبول"
        "result": {
            "ar": "مقبول", "score": 12,
            "message": "التباين مقبول. قد تصعب رؤية بعض التفاصيل."
        }
    },
    {
        "id": "CONTRAST_004",
        "condition": lambda f: f.get('contrast_level', 0.5) < t.get('weak', 0.41),
        # إذا كان التباين أقل من عتبة "ضعيف"
        "result": {
            "ar": "ضعيف", "score": 8,
            "message": "التباين ضعيف جداً. الصورة باهتة أو التفاصيل غير واضحة."
        }
    }
]

TYPOGRAPHY_RULES = [
    # المجموعة 4: قواعد الطباعة (6 قواعد)
    # هذه القواعد ثابتة (لا تستخدم عتبات من الداتا سيت)
    {
        "id": "TYPO_001",
        "condition": lambda f: f.get('font_count', 1) > 3,
        # إذا كان عدد الخطوط أكثر من 3
        "result": {
            "ar": "فوضوي", "score": 12,
            "message": "كثرة الخطوط تجعل التصميم غير احترافي. استخدم خطين كحد أقصى."
        }
    },
    {
        "id": "TYPO_002",
        "condition": lambda f: f.get('font_count', 1) == 2,
        # إذا كان عدد الخطوط 2 بالضبط (العدد المثالي)
        "result": {
            "ar": "ممتاز", "score": 25,
            "message": "عدد الخطوط مثالي. تباين جيد بين العناوين والنصوص."
        }
    },
    {
        "id": "TYPO_003",
        "condition": lambda f: f.get('font_size_variations', 1) < 2,
        # إذا كان عدد أحجام الخطوط أقل من 2 (لا يوجد تسلسل هرمي)
        "result": {
            "ar": "ضعيف", "score": 12,
            "message": "لا يوجد تسلسل هرمي في النصوص. استخدم 3 أحجام مختلفة على الأقل."
        }
    },
    {
        "id": "TYPO_004",
        "condition": lambda f: 2 <= f.get('font_size_variations', 1) <= 4,
        # إذا كان عدد أحجام الخطوط بين 2 و 4 (تسلسل هرمي جيد)
        "result": {
            "ar": "ممتاز", "score": 20,
            "message": "تسلسل هرمي جيد في أحجام النصوص."
        }
    },
    {
        "id": "TYPO_005",
        "condition": lambda f: f.get('min_font_size', 12) < 10,
        # إذا كان أصغر حجم خط أقل من 10pt
        "result": {
            "ar": "ضعيف", "score": 12,
            "message": "حجم النص صغير جداً ويصعب قراءته. استخدم 12pt كحد أدنى."
        }
    },
    {
        "id": "TYPO_006",
        "condition": lambda f: f.get('text_bg_contrast', 10) < 4.5,
        # إذا كان تباين النص مع الخلفية أقل من 4.5:1 (معيار WCAG AA)
        "result": {
            "ar": "ضعيف", "score": 12,
            "message": "تباين النص مع الخلفية ضعيف. استخدم 4.5:1 كحد أدنى."
        }
    }
]

WHITE_SPACE_RULES = [
    # المجموعة 5: قواعد المساحة البيضاء (4 قواعد)
    {
        "id": "WS_001",
        "condition": lambda f: f.get('white_space_ratio', 0.2) < 0.15,
        # إذا كانت المساحة البيضاء أقل من 15%
        "result": {
            "ar": "مزدحم", "score": 12,
            "message": "التصميم مزدحم جداً. اترك 20% مساحة بيضاء على الأقل للتنفس."
        }
    },
    {
        "id": "WS_002",
        "condition": lambda f: 0.15 <= f.get('white_space_ratio', 0.2) < 0.25,
        # إذا كانت المساحة البيضاء بين 15% و 25%
        "result": {
            "ar": "مقبول", "score": 12,
            "message": "المساحة البيضاء مقبولة لكن يمكن زيادتها قليلاً."
        }
    },
    {
        "id": "WS_003",
        "condition": lambda f: 0.25 <= f.get('white_space_ratio', 0.2) <= 0.45,
        # إذا كانت المساحة البيضاء بين 25% و 45% (النطاق المثالي)
        "result": {
            "ar": "ممتاز", "score": 25,
            "message": "مساحة بيضاء مناسبة. التصميم يتنفس بشكل جيد."
        }
    },
    {
        "id": "WS_004",
        "condition": lambda f: f.get('white_space_ratio', 0.2) > 0.45,
        # إذا كانت المساحة البيضاء أكبر من 45% (كبيرة جداً)
        "result": {
            "ar": "مقبول", "score": 15,
            "message": "مساحة بيضاء كبيرة. قد يبدو التصميم فارغاً."
        }
    }
]

CRAP_RULES = [
    # المجموعة 6: قواعد المحاذاة والتكرار والقرب (3 قواعد)
    {
        "id": "ALIGN_001",
        "condition": lambda f: f.get('alignment_violations', 0) == 0,
        # إذا كان عدد انتهاكات المحاذاة = 0 (ممتاز)
        "result": {
            "ar": "ممتاز", "score": 20,
            "message": "محاذاة ممتازة. جميع العناصر منظمة."
        }
    },
    {
        "id": "ALIGN_002",
        "condition": lambda f: f.get('alignment_violations', 0) > 2,
        # إذا كان عدد انتهاكات المحاذاة أكثر من 2
        "result": {
            "ar": "ضعيف", "score": 12,
            "message": "توجد عناصر غير محاذية. حدد محوراً واحداً والتزم به."
        }
    },
    {
        "id": "PROX_001",
        "condition": lambda f: f.get('white_space_ratio', 0.2) < 0.05,
        # إذا كانت المساحة البيضاء أقل من 5% (عناصر متلاصقة)
        "result": {
            "ar": "ضعيف", "score": 12,
            "message": "العناصر متلاصقة. استخدم مبدأ القرب لفصل المجموعات المختلفة."
        }
    }
]

ALL_RULES = COLOR_RULES + COMPOSITION_RULES + CONTRAST_RULES + TYPOGRAPHY_RULES + WHITE_SPACE_RULES + CRAP_RULES
# تجميع جميع القواعد في قائمة واحدة
# COLOR_RULES: 4 قواعد
# COMPOSITION_RULES: 4 قواعد
# CONTRAST_RULES: 4 قواعد
# TYPOGRAPHY_RULES: 6 قواعد
# WHITE_SPACE_RULES: 4 قواعد
# CRAP_RULES: 3 قواعد
# المجموع: 25 قاعدة
# هذه القائمة تُستورد في engine.py لتطبيقها على الميزات