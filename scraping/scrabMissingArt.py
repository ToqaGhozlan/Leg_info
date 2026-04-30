from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import json
import time
import os
from datetime import datetime

# ========================== إعداد المتصفح ==========================
options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
options.page_load_strategy = 'eager'

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 25)

# ========================== الملفات ==========================
links_file = r'C:\Users\user\Desktop\Legs\scraping\missed_legs_links_v02.json'
output_file = "qistas_laws_v02.json"

with open(links_file, 'r', encoding='utf-8-sig') as f:
    missed_legs = json.load(f)

urls = missed_legs

all_laws = []
if os.path.exists(output_file):
    with open(output_file, 'r', encoding='utf-8') as f:
        all_laws = json.load(f)
    print(f"تم تحميل {len(all_laws)} قانون سابق.")

print(f"عدد الروابط: {len(urls)}\n")

# ========================== JavaScript لسحب كل المواد دفعة وحدة ==========================
JS_EXTRACT = """
    var results = [];
    var subjects = document.querySelectorAll('div.subject-arabic-col');
    subjects.forEach(function(subject) {
        var articleNumber = '';
        var articleText = '';

        var link = subject.querySelector('a.rel-index-subject-link');
        if (link) {
            articleNumber = link.getAttribute('data-no') || '';
        }

        var spans = subject.querySelectorAll('span.page-word');
        var words = [];
        spans.forEach(function(span) {
            var t = span.textContent.trim();
            if (t) words.push(t);
        });
        articleText = words.join(' ');

        if (articleNumber || articleText) {
            results.push({
                article_number: articleNumber,
                title: 'المادة ' + articleNumber,
                text: articleText
            });
        }
    });
    return results;
"""

# ========================== الحلقة الرئيسية ==========================
for idx, url in enumerate(urls, 1):
    try:
        print(f"[{idx}/{len(urls)}] جاري تحميل: {url}")
        driver.get(url)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        time.sleep(2)
        print("   ✓ تم تحميل الصفحة")

        try:
            btn = wait.until(EC.element_to_be_clickable((By.ID, "view-all-subjects-btn")))
            driver.execute_script("arguments[0].click();", btn)
            print("   ✓ تم الضغط على زر تصفح مستمر")
        except:
            try:
                driver.execute_script("document.getElementById('view-all-subjects-btn').click();")
                print("   ✓ تم الضغط على زر تصفح مستمر (JS)")
            except Exception as e:
                print(f"   ✗ فشل الضغط على الزر: {e}")
                continue

        time.sleep(3)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.subject-arabic-col")))
        articles = driver.execute_script(JS_EXTRACT)
        print(f"   ✓ عدد المواد: {len(articles)}")

        try:
            law_title = driver.find_element(By.CSS_SELECTOR, "h1, .law-title, .page-title, .main-title").text.strip()
        except:
            law_title = driver.title.strip()

        law_data = {
            "url": url,
            "law_title": law_title,
            "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Articles": articles
        }

        if articles:
            all_laws.append(law_data)
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(all_laws, f, ensure_ascii=False, indent=2)
            print(f"   ✓ تم الحفظ")

            
        else:
            print("   ⚠ لم يتم استخراج أي مواد")

        time.sleep(2)

    except Exception as e:
        print(f"✗ خطأ في الرابط {idx}: {str(e)[:200]}")

print("\n✅ انتهى!")
print(f"   القوانين المحفوظة: {len(all_laws)}")
print(f"   الروابط المتبقية: {len(missed_legs)}")