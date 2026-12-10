# -*- coding: utf-8 -*-
"""Arabic for the word cards the book leaves without a translation.

The book prints no Arabic for these rows (mostly collocation entries and the
skill words). The meaning is ours, so every one of them says so on the card.
Nothing else about the card changes; rows the book already translates are left
alone, and the "no Arabic here" note is removed where we now supply one.
"""
import glob, os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

AR = {
"a large amount of": "كمية كبيرة من", "abroad": "في الخارج", "absolute": "مطلق", "absorb": "يمتص",
"abstract": "مجرد", "academic": "أكاديمي", "academy": "أكاديمية", "accept": "يقبل",
"access": "وصول / يصل إلى", "accessible": "متاح / سهل الوصول", "accumulate": "يتراكم",
"accumulated": "متراكم", "accuracy": "دقة", "accurate": "دقيق", "ache": "وجع",
"achievable": "قابل للتحقيق", "achieve": "يحقق", "achievement": "إنجاز", "acid": "حمض",
"acknowledge": "يعترف / يقرّ", "act": "يتصرف / يمثل", "action": "تصرف / فعل",
"activate": "ينشّط", "active": "نشيط", "actual": "فعلي", "adapt": "يتكيف",
"adaptation": "تكيّف", "add": "يضيف", "addict": "مدمن", "addictive": "مسبب للإدمان",
"additional": "إضافي", "address": "يتناول / يعالج", "admit": "يعترف", "adult": "بالغ",
"advantage": "ميزة", "advertise": "يعلن / يروّج", "advocate": "يناصر",
"afford": "يستطيع تحمّل التكلفة", "affordable": "في المتناول", "agency": "القدرة على الفعل",
"agree": "يوافق", "agriculture": "زراعة", "aim": "هدف / يهدف", "alarming": "مقلق",
"alert": "يقظ / تنبيه", "alongside": "إلى جانب", "ambition": "طموح", "analyse": "يحلل",
"analyze": "يحلل", "ancient": "قديم", "announce": "يعلن", "annual": "سنوي",
"anxiety": "قلق", "anxious": "قلق", "app": "تطبيق", "appear": "يظهر",
"apply": "يطبّق / يتقدم", "appreciate": "يقدّر", "approximately": "تقريباً",
"archaeology": "علم الآثار", "arena": "ساحة / حلبة", "argue": "يجادل", "art": "فن",
"artifact": "قطعة أثرية", "attend": "يحضر", "attention": "انتباه", "attract": "يجذب",
"attractive": "جذاب", "authentic": "أصيل", "average": "متوسط", "aversion": "نفور",
"avert": "يتجنب / يدفع", "aware": "مدرك", "awareness": "وعي", "balance": "توازن",
"balanced": "متوازن", "barrier": "حاجز", "bear": "يتحمّل", "begin": "يبدأ",
"behave": "يتصرف", "believe": "يعتقد", "belong": "ينتمي", "belonging": "انتماء",
"beneficial": "مفيد", "benefit": "فائدة / يستفيد", "bias": "تحيز", "biased": "متحيز",
"blame": "يلوم", "body": "جسد", "boost": "يعزز", "bound": "مرتبط / ملتزم",
"boundary": "حدود", "brand": "علامة تجارية", "breathtaking": "خلاب", "build": "يبني",
"burn": "يحرق", "campaign": "حملة", "capable": "قادر", "carbon": "كربون",
"carry": "يحمل", "carry out": "ينفّذ", "catch": "يمسك / يلتقط", "cause": "سبب / يسبب",
"celebrate": "يحتفل", "challenge": "تحدٍّ", "chance": "فرصة", "change": "تغيير",
"choice": "خيار", "choose": "يختار", "chronological": "زمني", "chronology": "تسلسل زمني",
"cite": "يستشهد", "citizen": "مواطن", "civilise": "يحضّر", "civilization": "حضارة",
"claim": "ادعاء / يدّعي", "cognitive": "معرفي", "collaborate": "يتعاون",
"collaboration": "تعاون", "collect": "يجمع", "collectivism": "جماعية",
"collectivist": "جماعي", "colossal": "هائل", "comfort": "راحة", "commit": "يلتزم",
"commitment": "التزام", "common": "شائع", "communicate": "يتواصل", "company": "شركة",
"compare": "يقارن", "compare ... with / to": "يقارن ... بـ", "comparison": "مقارنة",
"compete": "ينافس", "competent": "كفؤ", "competitive": "تنافسي", "compulsory": "إلزامي",
"concentrate": "يركّز", "concentration": "تركيز", "concern": "قلق / يهم",
"concerned": "قلق", "conclude": "يستنتج", "condition": "حالة / شرط",
"conduct": "يُجري / سلوك", "conference": "مؤتمر", "confide": "يفضي / يثق",
"confident": "واثق", "confirm": "يؤكد", "confuse": "يربك", "confusion": "ارتباك",
"connect": "يربط", "connected": "مرتبط", "consensus": "توافق", "consent": "موافقة",
"consequence": "نتيجة", "consequently": "بالتالي", "conservation": "حفاظ",
"conserve": "يحافظ على", "consider": "يعتبر", "considerable": "كبير",
"considerably": "بشكل كبير", "consist": "يتكوّن", "consistent": "متسق",
"consistently": "باستمرار", "constant": "ثابت", "construct": "يبني", "consult": "يستشير",
"consume": "يستهلك", "contemporary": "معاصر", "continue": "يستمر", "continuity": "استمرارية",
"contribute": "يساهم", "control": "يتحكم", "convert": "يحوّل", "convince": "يقنع",
"coordinate": "ينسّق", "cope": "يتعامل / يتكيف", "correct": "صحيح / يصحح",
"counsel": "يقدّم المشورة", "counseling": "إرشاد", "counselling": "إرشاد",
"countless": "لا يُحصى", "create": "يخلق", "creative": "مبدع", "crisis": "أزمة",
"criticise": "ينتقد", "culture": "ثقافة", "curate": "ينتقي / ينسّق",
"curated": "منتقى / منسّق", "curator": "أمين متحف", "cure": "علاج", "curious": "فضولي",
"current": "حالي", "currently": "حالياً", "cut": "يقطع",
}

SRC = "Our translation · the book prints none"
n = 0
for page in sorted(glob.glob(os.path.join(OUT, "l*", "vocab.html"))):
    s = open(page, encoding="utf-8").read()
    parts = s.split('<div class="vw"')
    out = [parts[0]]
    for seg in parts[1:]:
        w = re.search(r'data-w="([^"]*)"', seg)
        w = w.group(1) if w else ""
        if w in AR and 'class="armean"' not in seg:
            seg = re.sub(r'<div class="arnone">.*?</div>', '', seg, flags=re.S)
            block = '<div class="armean"><span class="arv">%s</span><span class="src">%s</span></div>' % (AR[w], SRC)
            m = re.search(r'<div class="srcrow">.*?</div>', seg, re.S) or re.search(r'<div class="vtop">.*?</div>', seg, re.S)
            if m:
                seg = seg[:m.end()] + block + seg[m.end():]
            else:
                seg = block + seg
            n += 1
        out.append(seg)
    new = '<div class="vw"'.join(out)
    if new != s:
        open(page, "w", encoding="utf-8").write(new)
print("armissing: %d cards given our Arabic" % n)
