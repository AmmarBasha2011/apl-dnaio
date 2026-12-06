"""مولّد تلقائياً — مكتبة dnaio لـ APL.

مكتبة dnaio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dnaio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DNAIO_FUNCS = {
    "دنيو_افتح": "dnaio.open",
    "دنيو_بيريديند_تو_ملف_بيريد_نهاية_ريدير": "dnaio.pairedend.TwoFilePairedEndReader",
    "دنيو_بيريديند_تو_ملف_بيريد_نهاية_ريدير_أغلق": "dnaio.pairedend.TwoFilePairedEndReader.close",
    "دنيو_بيريديند_تو_ملف_بيريد_نهاية_وريتير": "dnaio.pairedend.TwoFilePairedEndWriter",
    "دنيو_بيريديند_تو_ملف_بيريد_نهاية_وريتير_أغلق": "dnaio.pairedend.TwoFilePairedEndWriter.close",
    "دنيو_بيريديند_تو_ملف_بيريد_نهاية_وريتير_اكتب": "dnaio.pairedend.TwoFilePairedEndWriter.write",
    "دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_ريدير": "dnaio.pairedend.InterleavedPairedEndReader",
    "دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_ريدير_أغلق": "dnaio.pairedend.InterleavedPairedEndReader.close",
    "دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_وريتير": "dnaio.pairedend.InterleavedPairedEndWriter",
    "دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_وريتير_أغلق": "dnaio.pairedend.InterleavedPairedEndWriter.close",
    "دنيو_بيريديند_ينتيرليفيد_بيريد_نهاية_وريتير_اكتب": "dnaio.pairedend.InterleavedPairedEndWriter.write",
    "دنيو_تشونكس_اقرأ_بيريد_تشونكس": "dnaio.chunks.read_paired_chunks",
    "دنيو_تشونكس_اقرأ_تشونكس": "dnaio.chunks.read_chunks",
    "دنيو_ريديرس_بام_ريدير": "dnaio.readers.BamReader",
    "دنيو_ريديرس_بيناري_ملف_ريدير": "dnaio.readers.BinaryFileReader",
    "دنيو_ريديرس_بيناري_ملف_ريدير_أغلق": "dnaio.readers.BinaryFileReader.close",
    "دنيو_ريديرس_فاستا_ريدير": "dnaio.readers.FastaReader",
    "دنيو_ريديرس_فاستق_ريدير": "dnaio.readers.FastqReader",
    "دنيو_مولتيبليند_مولتيبل_فاستا_وريتير": "dnaio.multipleend.MultipleFastaWriter",
    "دنيو_مولتيبليند_مولتيبل_فاستا_وريتير_أغلق": "dnaio.multipleend.MultipleFastaWriter.close",
    "دنيو_مولتيبليند_مولتيبل_فاستا_وريتير_اكتب": "dnaio.multipleend.MultipleFastaWriter.write",
    "دنيو_مولتيبليند_مولتيبل_فاستا_وريتير_اكتب_يتيرابل": "dnaio.multipleend.MultipleFastaWriter.write_iterable",
    "دنيو_مولتيبليند_مولتيبل_فاستق_وريتير": "dnaio.multipleend.MultipleFastqWriter",
    "دنيو_مولتيبليند_مولتيبل_فاستق_وريتير_أغلق": "dnaio.multipleend.MultipleFastqWriter.close",
    "دنيو_مولتيبليند_مولتيبل_فاستق_وريتير_اكتب": "dnaio.multipleend.MultipleFastqWriter.write",
    "دنيو_مولتيبليند_مولتيبل_فاستق_وريتير_اكتب_يتيرابل": "dnaio.multipleend.MultipleFastqWriter.write_iterable",
    "دنيو_مولتيبليند_مولتيبل_ملف_ريدير": "dnaio.multipleend.MultipleFileReader",
    "دنيو_مولتيبليند_مولتيبل_ملف_ريدير_أغلق": "dnaio.multipleend.MultipleFileReader.close",
    "دنيو_وريتيرس_فاستا_وريتير": "dnaio.writers.FastaWriter",
    "دنيو_وريتيرس_فاستا_وريتير_اكتب": "dnaio.writers.FastaWriter.write",
    "دنيو_وريتيرس_فاستق_وريتير": "dnaio.writers.FastqWriter",
    "دنيو_وريتيرس_فاستق_وريتير_اكتب": "dnaio.writers.FastqWriter.write",
    "دنيو_وريتيرس_فاستق_وريتير_وريتيسيق": "dnaio.writers.FastqWriter.writeseq",
    "دنيو_وريتيرس_ملف_وريتير": "dnaio.writers.FileWriter",
    "دنيو_وريتيرس_ملف_وريتير_أغلق": "dnaio.writers.FileWriter.close",
    "دنيو_يكسيبتيونس_فاستا_فورمات_خطأ": "dnaio.exceptions.FastaFormatError",
    "دنيو_يكسيبتيونس_فاستق_فورمات_خطأ": "dnaio.exceptions.FastqFormatError",
    "دنيو_يكسيبتيونس_ملف_فورمات_خطأ": "dnaio.exceptions.FileFormatError",
    "دنيو_يكسيبتيونس_ونكنون_ملف_فورمات": "dnaio.exceptions.UnknownFileFormat",
    "دنيو_ينتيرفاسيس_بيريد_نهاية_ريدير": "dnaio.interfaces.PairedEndReader",
    "دنيو_ينتيرفاسيس_بيريد_نهاية_ريدير_أغلق": "dnaio.interfaces.PairedEndReader.close",
    "دنيو_ينتيرفاسيس_بيريد_نهاية_وريتير": "dnaio.interfaces.PairedEndWriter",
    "دنيو_ينتيرفاسيس_بيريد_نهاية_وريتير_أغلق": "dnaio.interfaces.PairedEndWriter.close",
    "دنيو_ينتيرفاسيس_بيريد_نهاية_وريتير_اكتب": "dnaio.interfaces.PairedEndWriter.write",
    "دنيو_ينتيرفاسيس_سينجل_نهاية_ريدير": "dnaio.interfaces.SingleEndReader",
    "دنيو_ينتيرفاسيس_سينجل_نهاية_ريدير_أغلق": "dnaio.interfaces.SingleEndReader.close",
    "دنيو_ينتيرفاسيس_سينجل_نهاية_وريتير": "dnaio.interfaces.SingleEndWriter",
    "دنيو_ينتيرفاسيس_سينجل_نهاية_وريتير_أغلق": "dnaio.interfaces.SingleEndWriter.close",
    "دنيو_ينتيرفاسيس_سينجل_نهاية_وريتير_اكتب": "dnaio.interfaces.SingleEndWriter.write",
    "دنيو_ينتيرفاسيس_مولتيبل_ملف_وريتير": "dnaio.interfaces.MultipleFileWriter",
    "دنيو_ينتيرفاسيس_مولتيبل_ملف_وريتير_أغلق": "dnaio.interfaces.MultipleFileWriter.close",
    "دنيو_ينتيرفاسيس_مولتيبل_ملف_وريتير_اكتب": "dnaio.interfaces.MultipleFileWriter.write",
    "دنيو_ينتيرفاسيس_مولتيبل_ملف_وريتير_اكتب_يتيرابل": "dnaio.interfaces.MultipleFileWriter.write_iterable",
}

DNAIO_CONSTS = {
}

IMPORT_MODULES = ['dnaio', 'dnaio.chunks', 'dnaio.exceptions', 'dnaio.interfaces', 'dnaio.multipleend', 'dnaio.pairedend', 'dnaio.readers', 'dnaio.writers']
IMPORT_CHECK = r"(?<![\w.])(?:dnaio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DNAIO_HELP = [
    "# dnaio - مكتبة dnaio للغة APL",
]

_DNAIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dnaio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DNAIO_CONSTS:
        return DNAIO_CONSTS[word]
    if word in DNAIO_FUNCS:
        return DNAIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DNAIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DNAIO_TOKEN.sub(_dnaio_replace, text)
