from pathlib import Path
import json
from playwright.sync_api import sync_playwright

out=Path('/home/ubuntu/video_slides'); out.mkdir(exist_ok=True)
slides=[
('افتتاح المؤتمر','جامعة الزاوية\nالمؤتمر العلمي الدولي الثالث لكليات التربية','التكامل التربوي والعلمي ركيزة أساسية للتنمية المستدامة','الدكتور حسن الشيباني','توظيف تطبيقات الذكاء الاصطناعي التوليدي في تدريس فقه العبادات والمعاملات\nفي التعليم الجامعي الليبي'),
('من المصدر إلى المحاضرة الذكية','مصدر موثق  ←  مخرج توليدي  ←  مراجعة  ←  تقويم','NotebookLM        ChatGPT        PowerPoint        الأستاذ المختص','تطبيق عملي في توظيف أداة الذكاء الاصطناعي التوليدي في التعليم الجامعي',''),
('الحالة: سلعة بسعرين','الثمن الحاضر (نقدًا)','5,000 دينار','الثمن المؤجل (12 شهرًا)','5,800 دينار','محور التحليل: تحديد الثمن الذي اتفق عليه الطرفان عند إبرام العقد.'),
('لا نترك الحكم للتوليد','تحديد الثمن','تجوز الزيادة في الثمن المؤجل عن الثمن الحال، ولا يصح البيع إلا إذا جزم العاقدان بالنقد أو التأجيل.','التأخر في السداد','لا يجوز إلزام المدين بأي زيادة على الدين بسبب التأخر؛ لأن ذلك ربا محرم.','المصدر: قرار مجمع الفقه الإسلامي الدولي رقم (51) (6/2)'),
('من سعرين إلى عقد منضبط','قبل التعاقد','5,000 نقدًا\n5,800 مؤجلًا','عند التعاقد','اختيار ثمن واحد محدد\nوالجزم به في العقد','بعد العقد','لا تُزاد المديونية\nبسبب التأخر'),
('تقويم نموذجي','تأخر مشترٍ في سداد قسط مستحق، فاشترط البائع 50 دينارًا عن كل شهر تأخير.','ما الحكم؟','الإجابة الصحيحة: ب','لا يجوز إلزام المدين بزيادة على الدين بسبب التأخر.','الزيادة الجائزة تدخل في الثمن المتفق عليه عند العقد، لا على دين مستقر.'),
('بوابة المراجعة البشرية','صحة المصدر والنص المنقول، ومطابقة الإحالة للأصل.','سلامة التصوير الفقهي، ومراعاة المذهب والخلاف عند الحاجة.','دقة المخطط أو الوسيط التعليمي وعدم تضليله.','ارتباط المحتوى بهدف واضح وصحة الإجابة والتقويم.','التقنية تنتج · الأستاذ يتحقق · الطالب يتعلم ويفكر')]

html='''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0;background:#17120f;font-family:"Noto Naskh Arabic","DejaVu Sans",sans-serif;color:#f1e9e1}.slide{width:1920px;height:1080px;padding:84px 120px;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(135deg,#1d1511,#302019);position:relative;overflow:hidden}.slide:before{content:"";position:absolute;inset:0;border:3px solid #b97f12;opacity:.35}.eyebrow{font-size:30px;color:#d9ad52;margin-bottom:25px;font-weight:700}.title{font-size:70px;line-height:1.22;color:#f0c56a;margin:0 0 30px;font-weight:800}.sub{font-size:42px;line-height:1.55;margin:10px 0;color:#f6eee4}.small{font-size:30px;line-height:1.6;color:#cbbdb0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:25px}.card{background:#241b17;border:2px solid #665044;border-radius:24px;padding:30px;min-height:180px}.label{font-size:30px;color:#7fd6ad;margin-bottom:10px;font-weight:700}.num{font-size:76px;color:#e8876b;font-weight:800}.body{font-size:34px;line-height:1.6}.flow{display:flex;gap:18px;align-items:center;justify-content:center;margin:35px 0}.node{background:#241b17;border:2px solid #b97f12;border-radius:18px;padding:28px 30px;font-size:35px;color:#f6eee4}.arrow{font-size:42px;color:#d9ad52}.three{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:25px}.three .card{text-align:center;min-height:260px}.three .label{font-size:34px;color:#e8876b}.check{font-size:36px;line-height:1.55;margin:14px 0;padding:20px 28px;border-right:8px solid #7fd6ad;background:#241b17;border-radius:16px}.stamp{margin-top:28px;text-align:center;border:4px solid #7fd6ad;color:#7fd6ad;border-radius:20px;padding:20px;font-size:42px;font-weight:800}.footer{position:absolute;bottom:42px;left:120px;right:120px;display:flex;justify-content:space-between;color:#9e8e81;font-size:24px}.accent{color:#7fd6ad;font-weight:700}.red{color:#e8876b;font-weight:700}
</style></head><body><div id="root"></div><script>const data=%s;let i=Number(new URLSearchParams(location.search).get('i')||0);let d=data[i];let h='';
if(i===0) h=`<div class="eyebrow">ترحيب بالحضور الكريم</div><div class="title">${d[1].replace(/\\n/g,'<br>')}</div><div class="sub">${d[2]}</div><div class="small" style="margin-top:35px">${d[3]}<br><span class="accent">${d[4].replace(/\\n/g,'<br>')}</span></div>`;
if(i===1) h=`<div class="eyebrow">المسار التعليمي</div><div class="title">${d[0]}</div><div class="flow">${d[2].split('        ').map((x,j)=>`<div class="node">${x}</div>${j<3?'<div class="arrow">←</div>':''}`).join('')}</div><div class="sub" style="text-align:center">${d[3]}</div>`;
if(i===2) h=`<div class="eyebrow">الحالة</div><div class="title">${d[0]}</div><div class="grid"><div class="card"><div class="label">${d[1]}</div><div class="num">${d[2]}</div></div><div class="card"><div class="label">${d[3]}</div><div class="num">${d[4]}</div></div></div><div class="sub" style="margin-top:40px">${d[5]}</div>`;
if(i===3) h=`<div class="eyebrow">الرجوع إلى المصدر الموثق</div><div class="title">${d[0]}</div><div class="grid"><div class="card"><div class="label">${d[1]}</div><div class="body">${d[2]}</div></div><div class="card"><div class="label">${d[3]}</div><div class="body">${d[4]}</div></div></div><div class="small" style="margin-top:30px">${d[5]}</div>`;
if(i===4) h=`<div class="eyebrow">المخطط البصري</div><div class="title">${d[0]}</div><div class="three"><div class="card"><div class="label">${d[1]}</div><div class="body">${d[2].replace(/\\n/g,'<br>')}</div></div><div class="card"><div class="label">${d[3]}</div><div class="body">${d[4].replace(/\\n/g,'<br>')}</div></div><div class="card"><div class="label">${d[5]}</div><div class="body">${d[6].replace(/\\n/g,'<br>')}</div></div></div>`;
if(i===5) h=`<div class="eyebrow">سؤال تقويمي</div><div class="title">${d[0]}</div><div class="sub">${d[1]}</div><div class="card" style="margin-top:26px"><div class="label">${d[2]}</div><div class="body">${d[3]}</div></div><div class="small" style="margin-top:25px">${d[4]}<br>${d[5]}</div>`;
if(i===6) h=`<div class="eyebrow">الخاتمة</div><div class="title">${d[0]}</div><div class="check">✓ ${d[1]}</div><div class="check">✓ ${d[2]}</div><div class="check">✓ ${d[3]}</div><div class="check">✓ ${d[4]}</div><div class="stamp">${d[5]}</div>`;
document.getElementById('root').innerHTML=`<main class="slide">${h}<div class="footer"><span>جامعة الزاوية · المؤتمر العلمي الدولي الثالث لكليات التربية</span><span>${i+1} / 7</span></div></main>`;</script></body></html>''' % json.dumps(slides, ensure_ascii=False)

path=out/'slides.html'; path.write_text(html,encoding='utf-8')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--font-render-hinting=none'])
    page=browser.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
    for i in range(len(slides)):
        page.goto(f'file://{path}?i={i}')
        page.screenshot(path=str(out/f'slide_{i:02d}.png'))
    browser.close()
print('rendered',len(slides),'slides')
