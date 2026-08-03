from app.analyzers.homoglyph_analyzer import analyze_homoglyph

urls = [

    "https://google.com",

    "https://g00gle.com",

    "https://micr0soft-login.net",

    "https://paypa1.com",

    "https://app1e.com",

    "https://amaz0n-support.com",

    "https://github.com",

    "https://githu8.com",

]

for url in urls:

    print("=" * 60)

    print(url)

    print(analyze_homoglyph(url))