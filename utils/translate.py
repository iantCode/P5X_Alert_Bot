import deepl

def deepl_translate_text(text: str, target_lang: str = "EN-US") -> str:
    auth_key = "YOUR DEEPL_AUTH_KEY"
    translator = deepl.Translator(auth_key)
    result = translator.translate_text(text, target_lang=target_lang)
    return result.text