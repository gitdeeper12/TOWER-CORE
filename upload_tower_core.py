#!/usr/bin/env python3

"""TOWER-CORE v1.0.0 Upload - PyPI"""

import requests
import hashlib
import os
import glob

# التوكن الجديد لـ TOWER-CORE

print("="*60)
print("🗼 TOWER-CORE v1.0.0 Upload - PyPI")
print("="*60)
print("A Critical Framework for Structural Integrity Assessment")
print("Dynamic Stability Monitoring and Safety Governance in Vertical Tower Systems")
print("Domain: Structural Safety & Reliability Engineering · TOWER-SAFETY-01")
print("="*60)

# قراءة README.md
with open('README.md', 'r', encoding='utf-8') as f:
    readme = f.read()
print(f"📄 README.md: {len(readme)} characters")

# البحث عن ملفات التوزيع
wheel_files = glob.glob("dist/*.whl")
tar_files = glob.glob("dist/*.tar.gz")

if not wheel_files and not tar_files:
    print("\n❌ No distribution files found. Building package...")
    os.system("python -m build")
    
    wheel_files = glob.glob("dist/*.whl")
    tar_files = glob.glob("dist/*.tar.gz")

print(f"\n📦 Distribution files:")
for f in wheel_files + tar_files:
    print(f"   • {os.path.basename(f)}")

upload_success = False

for filepath in wheel_files + tar_files:
    filename = os.path.basename(filepath)
    print(f"\n📤 Uploading: {filename}")

    # تحديد نوع الملف
    if filename.endswith('.tar.gz'):
        filetype = 'sdist'
        pyversion = 'source'
    else:
        filetype = 'bdist_wheel'
        pyversion = 'py3'

    # حساب الهاشات
    with open(filepath, 'rb') as f:
        content = f.read()
    md5_hash = hashlib.md5(content).hexdigest()
    sha256_hash = hashlib.sha256(content).hexdigest()

    # بيانات الرفع لـ TOWER-CORE
    data = {
        ':action': 'file_upload',
        'metadata_version': '2.1',
        'name': 'tower-core-engine',
        'version': '1.0.0',
        'filetype': filetype,
        'pyversion': pyversion,
        'md5_digest': md5_hash,
        'sha256_digest': sha256_hash,
        'description': readme,
        'description_content_type': 'text/markdown',
        'author': 'Samir Baladi',
        'author_email': 'gitdeeper@gmail.com',
        'license': 'MIT',
        'summary': 'TOWER-CORE: A Critical Framework for Structural Integrity Assessment, Dynamic Stability Monitoring, and Safety Governance in Vertical Tower Systems',
        'home_page': 'https://tower-core.netlify.app',
        'requires_python': '>=3.9',
        'keywords': 'structural-integrity, dynamic-stability, fatigue-assessment, overturning-stability, natural-frequency-monitoring, SSI-COV, Palmgren-Miner, tower-safety, structural-health-monitoring'
    }

    # رفع الملف
    with open(filepath, 'rb') as f:
        response = requests.post(
            'https://upload.pypi.org/legacy/',
            files={'content': (filename, f, 'application/octet-stream')},
            data=data,
            auth=('__token__', TOKEN),
            timeout=90,
            headers={'User-Agent': 'TOWER-CORE-Uploader/1.0.0'}
        )

    print(f"   Status: {response.status_code}")

    if response.status_code == 200:
        print("   ✅✅✅ SUCCESS!")
        upload_success = True
    else:
        print(f"   ❌ Error: {response.text[:300]}")
        if response.status_code == 403:
            print("\n   ⚠️ Permission denied. Please check:")
            print("      1. Token permissions (requires 'Upload' scope)")
            print("      2. Package name 'tower-core-engine' is available")
        elif response.status_code == 400:
            print("\n   ⚠️ Bad request. Please check metadata.")

print("\n" + "="*60)
if upload_success:
    print("✅ TOWER-CORE v1.0.0 uploaded successfully!")
    print("🔗 https://pypi.org/project/tower-core-engine/1.0.0/")
else:
    print("⚠️ Upload completed with some issues.")
    print("🔗 https://pypi.org/project/tower-core-engine/")
print("="*60)

print("\n📦 Install TOWER-CORE:")
print("   pip install tower-core-engine")
print("")
print("📖 Documentation:")
print("   https://tower-core.netlify.app")
print("")
print("🗼 Real-Time Structural Dashboard:")
print("   https://tower-core.netlify.app/dashboard")
