import pandas as pd

# 1. قراءة الملف الذي يحتوي على مشاكل التنظيف
df = pd.read_csv('SuperMarket_Analysis_Dirty.csv')
print("قبل التنظيف - عدد الصفوف والأعمدة:", df.shape)

# 2. حذف الصفوف الفارغة تماماً (يعادل Remove Blank Rows)
df = df.dropna(how='all').reset_index(drop=True)

# 3. تنظيف المسافات الزائدة وتوحيد حالة الأحرف في الأعمدة النصية (يعادل Trim + Capitalize Each Word)
text_cols = ['Branch', 'City', 'Customer type', 'Gender', 'Product line', 'Payment']
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()

# 4. حذف الصفوف المكررة بناءً على Invoice ID (يعادل Remove Duplicates)
df = df.drop_duplicates(subset=['Invoice ID'], keep='first').reset_index(drop=True)

# 5. تحويل عمود التاريخ Date وعمود الوقت Time
df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y').dt.date
df['Time'] = pd.to_datetime(df['Time'], format='%I:%M:%S %p').dt.time

# التحقق من النتيجة
print("بعد التنظيف - عدد الصفوف والأعمدة:", df.shape)
print("عدد الصفوف الفارغة المتبقية:", df.isna().all(axis=1).sum())
print("عدد التكرارات المتبقية في Invoice ID:", df['Invoice ID'].duplicated().sum())

# 6. حفظ النسخة النظيفة
df.to_csv('SuperMarket_Analysis_Cleaned.csv', index=False)