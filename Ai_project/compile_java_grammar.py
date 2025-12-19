# compile_java_grammar.py
import os
import tree_sitter

# المسار المطلق للمجلد الذي يتم فيه تشغيل السكريبت (/app/)
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 

# 1. المسار الذي تم فيه تنزيل قواعد Java (نسبة إلى BASE_DIR)
JAVA_GRAMMAR_PATH = os.path.join(BASE_DIR, 'build', 'grammars', 'tree-sitter-java')

# 2. المسار الناتج لملف التجميع الثنائي
OUTPUT_PATH = os.path.join(BASE_DIR, 'build', 'java-languages.so') 

print(f"Building Java Tree-sitter library to {OUTPUT_PATH}...")

# 🟢 التعديل الحاسم: استخدام الصيغة الصحيحة للإصدار الحديث
tree_sitter.build_library(
    OUTPUT_PATH,
    [JAVA_GRAMMAR_PATH]
)

print("Java Tree-sitter library compiled successfully!")