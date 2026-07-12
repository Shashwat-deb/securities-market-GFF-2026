import requests

def translate_text(text: str, target_lang: str = "hi"):
    """
    Real API call to MyMemory Translation API.
    """
    url = "https://api.mymemory.translated.net/get"
    params = {
        "q": text,
        "langpair": f"en|{target_lang}"
    }
    try:
        response = requests.get(url, params=params)
        data = response.json()
        if response.status_code == 200 and data.get("responseData"):
            return data["responseData"]["translatedText"]
    except Exception as e:
        print(f"Translation failed: {e}")
    return f"[Translation Error] {text}"
