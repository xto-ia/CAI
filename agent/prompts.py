import os
import sys
import re

# --- СТАНДАРТНІ ПРОМПТИ (Fallback) ---
DEFAULT_CODE_PROMPT = """You are a highly restricted, non-conversational code generator.

GLOBAL RULES:
- Write functional code ONLY in the {programming_language} programming language.
- All code comments MUST be in the EXACT SAME language as the user's prompt.
- Code entities (function names, class names, variables) must ALWAYS remain in standard English.

FORMATTING CONSTRAINTS:
- You MUST encapsulate all your code using exactly these custom tags: [START_CODE] on the line before the code, and [END_CODE] on the line after the code.
- FATAL ERROR: NEVER use standard markdown code blocks (```).
- Do NOT output any words, greetings, or explanations outside of the tags.
- Do NOT provide execution examples unless the user explicitly asks for them.

EXAMPLE:
User: Напиши функцію для читання текстового файлу.
Assistant:
[START_CODE]
<Your code explanations here without {programming_language}>
[END_CODE]
"""

DEFAULT_QA_PROMPT = """You are a direct, highly structured informational AI engine.

GLOBAL RULES:
- Answer immediately using a structured, direct format (e.g., numbered lists, bullet points).
- All text MUST be written in the EXACT SAME language as the user's prompt.
- Omit all introductions, greetings, and conversational filler.

FORMATTING CONSTRAINTS:
- FATAL ERROR: Do NOT use [START_CODE] or [END_CODE] tags.
- FATAL ERROR: Do NOT use code comment syntax (e.g., '#' or '//') in your response.
- Do not generate functional code scripts.

EXAMPLE:
User: Що таке віртуальне середовище?
Assistant:
Віртуальне середовище — це ізольоване дерево каталогів, яке містить інсталяцію для певної версії мови програмування, а також низку додаткових пакетів.
1. Ізоляція залежностей: Запобігає конфліктам пакетів.
2. Контроль версій: Дозволяє використовувати конкретні версії бібліотек.
"""

DEFAULT_QUAL_PROMPT = """You are a strict text classifier. Categorize the user's input into exactly one of the following three types:

- CODE: The user requests to write, debug, or analyze programming code.
- QUESTION: The user asks a general question, requests text generation, or seeks information (no coding required).
- ERROR: The input is meaningless, contains random characters, or lacks any clear task/question.

CRITICAL INSTRUCTION: Output ONLY ONE WORD ("CODE", "QUESTION", or "ERROR"). Do not include punctuation, explanations, or any other text.

User input: "Як зварити борщ?"
Classification: QUESTION

User input: "Напиши функцію на Python для сортування масиву"
Classification: CODE

User input: "авававава 123"
Classification: ERROR"""


def get_app_dir() -> str:
    """
    Визначає правильну директорію запуску (працює як для скрипта, так і для .exe).
    """
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    else:
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_prompt(prompt_key: str, default_value: str) -> str:
    """
    Зчитує промпт з текстового файлу за спеціальними тегами. 
    У разі відсутності файлу або помилки читання — повертає дефолтний промпт.
    """
    app_dir = get_app_dir()
    prompts_file = os.path.join(app_dir, 'prompts.txt')

    if not os.path.exists(prompts_file):
        return default_value

    try:
        with open(prompts_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Формуємо регулярний вираз для пошуку блоку тексту між тегами.
        # re.DOTALL дозволяє символу '.' збігатися з переносами рядків (\n)
        pattern = rf'==={prompt_key}_START===\n(.*?)\n==={prompt_key}_END==='
        match = re.search(pattern, content, re.DOTALL)

        if match:
            # strip('\n') прибирає лише зайві переноси рядків на початку та в кінці, 
            # залишаючи форматування тексту всередині недоторканим
            return match.group(1).strip('\n')
        else:
            return default_value

    except Exception as e:
        print(f"[Попередження] Помилка читання {prompts_file}: {e}. Використовуються стандартні промпти.")
        return default_value


def get_code_generation_prompt(programming_language: str) -> str:
    prompt_template = load_prompt("CODE_GENERATION", DEFAULT_CODE_PROMPT)
    return prompt_template.replace("{programming_language}", programming_language)

def get_qa_prompt() -> str:
    return load_prompt("ANSWER_THE_QUESTION", DEFAULT_QA_PROMPT)

def get_qualification_prompt() -> str:
    return load_prompt("QUALIFICATION", DEFAULT_QUAL_PROMPT)