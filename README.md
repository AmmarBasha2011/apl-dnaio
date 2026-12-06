# مكتبة dnaio للغة APL

مكتبة dnaio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dnaio`.

## التثبيت

```
عمار مكتبة تحميل dnaio
```

أو من داخل مشروعك:

```apl
استورد dnaio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dnaio`، فلازم تكون متسطبة:

```
pip install dnaio
```

## الكلمات اللي بتضيفها

**53 عنصراً عربياً** (الدوال: 53، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دنيو_افتح` | `dnaio.open` | دالة |
| `دنيو_بيريديند_تو_ملف_بيريد_نهاية_ريدير` | `dnaio.pairedend.TwoFilePairedEndReader` | دالة |
| `دنيو_بيريديند_تو_ملف_بيريد_نهاية_ريدير_أغلق` | `dnaio.pairedend.TwoFilePairedEndReader.close` | دالة |
| `دنيو_بيريديند_تو_ملف_بيريد_نهاية_وريتير` | `dnaio.pairedend.TwoFilePairedEndWriter` | دالة |
| `دنيو_بيريديند_تو_ملف_بيريد_نهاية_وريتير_أغلق` | `dnaio.pairedend.TwoFilePairedEndWriter.close` | دالة |
| `دنيو_بيريديند_تو_ملف_بيريد_نهاية_وريتير_اكتب` | `dnaio.pairedend.TwoFilePairedEndWriter.write` | دالة |
| `دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_ريدير` | `dnaio.pairedend.InterleavedPairedEndReader` | دالة |
| `دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_ريدير_أغلق` | `dnaio.pairedend.InterleavedPairedEndReader.close` | دالة |
| `دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_وريتير` | `dnaio.pairedend.InterleavedPairedEndWriter` | دالة |
| `دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_وريتير_أغلق` | `dnaio.pairedend.InterleavedPairedEndWriter.close` | دالة |
| `دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_وريتير_اكتب` | `dnaio.pairedend.InterleavedPairedEndWriter.write` | دالة |
| `دنيو_تشونكس_اقرأ_بيريد_تشونكس` | `dnaio.chunks.read_paired_chunks` | دالة |
| `دنيو_تشونكس_اقرأ_تشونكس` | `dnaio.chunks.read_chunks` | دالة |
| `دنيو_ريديرس_بام_ريدير` | `dnaio.readers.BamReader` | دالة |
| `دنيو_ريديرس_بيناري_ملف_ريدير` | `dnaio.readers.BinaryFileReader` | دالة |
| `دنيو_ريديرس_بيناري_ملف_ريدير_أغلق` | `dnaio.readers.BinaryFileReader.close` | دالة |
| `دنيو_ريديرس_فاستا_ريدير` | `dnaio.readers.FastaReader` | دالة |
| `دنيو_ريديرس_فاستق_ريدير` | `dnaio.readers.FastqReader` | دالة |
| `دنيو_مولتيبليند_مولتيبل_فاستا_وريتير` | `dnaio.multipleend.MultipleFastaWriter` | دالة |
| `دنيو_مولتيبليند_مولتيبل_فاستا_وريتير_أغلق` | `dnaio.multipleend.MultipleFastaWriter.close` | دالة |
| `دنيو_مولتيبليند_مولتيبل_فاستا_وريتير_اكتب` | `dnaio.multipleend.MultipleFastaWriter.write` | دالة |
| `دنيو_مولتيبليند_مولتيبل_فاستا_وريتير_اكتب_يتيرابل` | `dnaio.multipleend.MultipleFastaWriter.write_iterable` | دالة |
| `دنيو_مولتيبليند_مولتيبل_فاستق_وريتير` | `dnaio.multipleend.MultipleFastqWriter` | دالة |
| `دنيو_مولتيبليند_مولتيبل_فاستق_وريتير_أغلق` | `dnaio.multipleend.MultipleFastqWriter.close` | دالة |
| `دنيو_مولتيبليند_مولتيبل_فاستق_وريتير_اكتب` | `dnaio.multipleend.MultipleFastqWriter.write` | دالة |
| `دنيو_مولتيبليند_مولتيبل_فاستق_وريتير_اكتب_يتيرابل` | `dnaio.multipleend.MultipleFastqWriter.write_iterable` | دالة |
| `دنيو_مولتيبليند_مولتيبل_ملف_ريدير` | `dnaio.multipleend.MultipleFileReader` | دالة |
| `دنيو_مولتيبليند_مولتيبل_ملف_ريدير_أغلق` | `dnaio.multipleend.MultipleFileReader.close` | دالة |
| `دنيو_وريتيرس_فاستا_وريتير` | `dnaio.writers.FastaWriter` | دالة |
| `دنيو_وريتيرس_فاستا_وريتير_اكتب` | `dnaio.writers.FastaWriter.write` | دالة |
| `دنيو_وريتيرس_فاستق_وريتير` | `dnaio.writers.FastqWriter` | دالة |
| `دنيو_وريتيرس_فاستق_وريتير_اكتب` | `dnaio.writers.FastqWriter.write` | دالة |
| `دنيو_وريتيرس_فاستق_وريتير_وريتيسيق` | `dnaio.writers.FastqWriter.writeseq` | دالة |
| `دنيو_وريتيرس_ملف_وريتير` | `dnaio.writers.FileWriter` | دالة |
| `دنيو_وريتيرس_ملف_وريتير_أغلق` | `dnaio.writers.FileWriter.close` | دالة |
| `دنيو_يكسيبتيونس_فاستا_فورمات_خطأ` | `dnaio.exceptions.FastaFormatError` | دالة |
| `دنيو_يكسيبتيونس_فاستق_فورمات_خطأ` | `dnaio.exceptions.FastqFormatError` | دالة |
| `دنيو_يكسيبتيونس_ملف_فورمات_خطأ` | `dnaio.exceptions.FileFormatError` | دالة |
| `دنيو_يكسيبتيونس_ونكنون_ملف_فورمات` | `dnaio.exceptions.UnknownFileFormat` | دالة |
| `دنيو_ينتيرفاسيس_بيريد_نهاية_ريدير` | `dnaio.interfaces.PairedEndReader` | دالة |
| `دنيو_ينتيرفاسيس_بيريد_نهاية_ريدير_أغلق` | `dnaio.interfaces.PairedEndReader.close` | دالة |
| `دنيو_ينتيرفاسيس_بيريد_نهاية_وريتير` | `dnaio.interfaces.PairedEndWriter` | دالة |
| `دنيو_ينتيرفاسيس_بيريد_نهاية_وريتير_أغلق` | `dnaio.interfaces.PairedEndWriter.close` | دالة |
| `دنيو_ينتيرفاسيس_بيريد_نهاية_وريتير_اكتب` | `dnaio.interfaces.PairedEndWriter.write` | دالة |
| `دنيو_ينتيرفاسيس_سينجل_نهاية_ريدير` | `dnaio.interfaces.SingleEndReader` | دالة |
| `دنيو_ينتيرفاسيس_سينجل_نهاية_ريدير_أغلق` | `dnaio.interfaces.SingleEndReader.close` | دالة |
| `دنيو_ينتيرفاسيس_سينجل_نهاية_وريتير` | `dnaio.interfaces.SingleEndWriter` | دالة |
| `دنيو_ينتيرفاسيس_سينجل_نهاية_وريتير_أغلق` | `dnaio.interfaces.SingleEndWriter.close` | دالة |
| `دنيو_ينتيرفاسيس_سينجل_نهاية_وريتير_اكتب` | `dnaio.interfaces.SingleEndWriter.write` | دالة |
| `دنيو_ينتيرفاسيس_مولتيبل_ملف_وريتير` | `dnaio.interfaces.MultipleFileWriter` | دالة |
| `دنيو_ينتيرفاسيس_مولتيبل_ملف_وريتير_أغلق` | `dnaio.interfaces.MultipleFileWriter.close` | دالة |
| `دنيو_ينتيرفاسيس_مولتيبل_ملف_وريتير_اكتب` | `dnaio.interfaces.MultipleFileWriter.write` | دالة |
| `دنيو_ينتيرفاسيس_مولتيبل_ملف_وريتير_اكتب_يتيرابل` | `dnaio.interfaces.MultipleFileWriter.write_iterable` | دالة |
