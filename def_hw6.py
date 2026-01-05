from datetime import date

# Исходное письмо для тестирования
email = {
    "subject": "Quarterly Report",
    "from": "Alice.Cooper@Company. ",
    "to": " bob_smith@Gmail.com ",
    "body": "Hello Bob,\n\tHere is the quarterly report.\n\tPlease review and let me know your feedback."
            "\n\nBest,\nAlice",
    "date": "2025.11.16",
}


# 1. Нормализация email адресов
def normalize_addresses(email_dict: dict) -> dict:
    """
    Возвращает email, в котором адреса приведены к нижнему регистру
    и очищены от пробелов по краям.
    """
    normalized = email_dict.copy()
    normalized["from"] = normalized.get("from", "").strip().lower()
    normalized["to"] = normalized.get("to", "").strip().lower()
    return normalized


# 2. Сокращенная версия тела письма
def add_short_body(email_dict: dict) -> dict:
    """
    Возвращает email с новым ключом email["short_body"] —
    первые 10 символов тела письма + "...".
    """
    result = email_dict.copy()
    body = result.get("body", "")
    clean_body = body.replace("\n", " ").replace("\t", " ")
    result["short_body"] = (
        clean_body[:10] + "..." if len(clean_body) > 10 else clean_body
    )
    return result


# 3. Очистка текста письма
def clean_body_text(body: str) -> str:
    """
    Заменяет табы и переводы строк на пробелы.
    """
    return body.replace("\n", " ").replace("\t", " ").replace("\r", " ")


# 4. Формирование итогового текста письма
def build_sent_text(email: dict) -> str:

    return f"""Кому: {email['to']}, от {email['from']}
Тема: {email['subject']}, дата {email['date']}
{email['body']}"""


# 5. Проверка пустоты темы и тела
def check_empty_fields(subject: str, body: str) -> tuple[bool, bool]:
    """
    Возвращает кортеж (is_subject_empty, is_body_empty).
    True, если поле пустое.
    """
    is_subject_empty = not subject.strip()
    is_body_empty = not body.strip()
    return is_subject_empty, is_body_empty


# 6. Маска email отправителя
def mask_sender_email(login: str, domain: str) -> str:
    """
    Возвращает маску email: первые 2 символа логина + "***@" + домен.
    """
    return login[:2] + "***@" + domain.strip()


# 7. Проверка корректности email
def get_correct_email(email_list: list[str]) -> list[str]:
    """
    Возвращает список корректных email.
    """
    correct_email_list = []
    valid_domains = [".com", ".ru", ".net"]

    for email_addr in email_list:
        clean_email = email_addr.strip().lower()
        if clean_email and "@" in clean_email:
            domain_part = clean_email.split("@")[1]
            if any(domain_part.endswith(domain) for domain in valid_domains):
                correct_email_list.append(clean_email)

    return correct_email_list


# 8. Создание словаря письма
def create_email(sender: str, recipient: str, subject: str, body: str) -> dict:
    """
    Создает словарь email с базовыми полями:
    'sender', 'recipient', 'subject', 'body'
    """
    return {
        "sender": sender.strip(),
        "recipient": recipient.strip(),
        "subject": subject.strip(),
        "body": body,
    }


# 9. Добавление даты отправки
def add_send_date(email_dict: dict) -> dict:
    """
    Возвращает email с добавленным ключом email["date"] —
    текущая дата в формате YYYY-MM-DD.
    """
    result = email_dict.copy()
    result["send_date"] = date.today().strftime("%Y-%m-%d")
    return result


# 10. Получение логина и домена
def extract_login_domain(address: str) -> tuple[str, str]:

    if "@" not in address:
        raise ValueError(f"Строка '{address}' не является email-адресом")

    login, domain = address.strip().split("@", maxsplit=1)

    # Доп.проверки
    if not login:  # Если логин пустой
        raise ValueError(f"Логин не может быть пустым в адресе: '{address}'")

    if not domain:  # Если домен пустой
        raise ValueError(f"Домен не может быть пустым в адресе: '{address}'")

    return login, domain


# Список emails для проверки работы функции
test_emails = [
    # Корректные адреса
    "user@gmail.com",
    "admin@company.ru",
    "test_123@service.net",
    "Example.User@domain.com",
    "default@study.com",
    " hello@corp.ru  ",
    "user@site.NET",
    "user@domain.coM",
    "user.name@domain.ru",
    "usergmail.com",
    "user@domain",
    "user@domain.org",
    "@mail.ru",
    "name@.com",
    "name@domain.comm",
    "",
    "   ",
]


# Дополнительная функция для применения маски к словарю письма
def apply_sender_mask(email_dict: dict) -> dict:
    """
    Применяет маску к отправителю в словаре письма.
    """
    result = email_dict.copy()
    if "from" in result:
        login, domain = extract_login_domain(result["from"])
        result["masked_from"] = mask_sender_email(login, domain)
    return result


# Пример использования функций
if __name__ == "__main__":
    print("Исходное письмо:")
    print(email)
    print("\n" + "=" * 50)

    # 1. Нормализация адресов
    normalized = normalize_addresses(email)
    print("1. После нормализации адресов:")
    print(f"   Отправитель: '{normalized['from']}'")
    print(f"   Получатель: '{normalized['to']}'")

    # 2. Добавление короткого тела
    with_short_body = add_short_body(email)
    print("\n2. С коротким телом:")
    print(f"   short_body: '{with_short_body.get('short_body', '')}'")

    # 3. Очистка текста
    cleaned_body = clean_body_text(email["body"])
    print("\n3. Очищенный текст:")
    print(f"   {cleaned_body[:50]}...")

    # 4. Формирование итогового текста
    sent_text = build_sent_text(email)
    print("\n4. Форматированный текст:")
    print(sent_text)

    # 5. Проверка пустоты полей
    is_subj_empty, is_body_empty = check_empty_fields(email["subject"], email["body"])
    print("\n5. Проверка пустоты полей:")
    print(f"   Тема пуста: {is_subj_empty}")
    print(f"   Тело пусто: {is_body_empty}")

    # 6. Маска email
    login, domain = extract_login_domain(email["from"])
    masked = mask_sender_email(login, domain)
    print("\n6. Маска email отправителя:")
    print(f"   Исходный: {email['from']}")
    print(f"   Маска: {masked}")

    # 7. Проверка корректности email
    correct_list = get_correct_email(test_emails)
    print("\n7. Корректные email из test_emails:")
    print(f"   Найдено {len(correct_list)} корректных адресов")
    for addr in correct_list[:5]:  # Показываем первые 5
        print(f"   - {addr}")

    # 8. Создание письма
    new_email = create_email(
        sender="test@example.com",
        recipient="user@domain.ru",
        subject="Test Subject",
        body="Test body content",
    )
    print("\n8. Созданное письмо:")
    print(f"   {new_email}")

    # 9. Добавление даты
    dated_email = add_send_date(new_email)
    print("\n9. С датой отправки:")
    print(f"   send_date: {dated_email.get('send_date', '')}")

    # 10. Извлечение логина и домена
    test_address = "user.name@company.ru"
    extracted_login, extracted_domain = extract_login_domain(test_address)
    print("\n10. Извлечение логина и домена:")
    print(f"   Адрес: {test_address}")
    print(f"   Логин: {extracted_login}")
    print(f"   Домен: {extracted_domain}")
