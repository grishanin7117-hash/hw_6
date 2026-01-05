from def_hw6 import (
    add_send_date,
    add_short_body,
    build_sent_text,
    check_empty_fields,
    clean_body_text,
    create_email,
    extract_login_domain,
    get_correct_email,
    mask_sender_email,
)


def sender_email(
    recipient_list: list[str], subject: str, message: str, *, sender="qwerty@ya.com"
) -> list[dict]:
    # 1. Проверить, что recipient_list не пустой
    if not recipient_list:
        return []

    # 2. Проверить корректность email отправителя и получателей
    correct_sender_list = get_correct_email([sender])
    valid_recipients = get_correct_email(recipient_list)
    if not correct_sender_list:  # Отправитель некорректен
        return []

    correct_sender = correct_sender_list[0]
    correct_recipients = get_correct_email(recipient_list)

    # 3. Проверить пустоту темы и тела письма
    is_subject_empty, is_body_empty = check_empty_fields(subject, message)
    if is_subject_empty or is_body_empty:
        return []

    # 4. Исключить отправку самому себе
    valid_recipients = [r for r in valid_recipients if r != sender]
    if not valid_recipients:
        return []

    # 5. Нормализация данных
    clean_subject = subject.strip()
    clean_body = clean_body_text(message)

    emails: list[dict] = []

    # 6. Создать письмо для каждого получателя
    for recipient in valid_recipients:
        email = create_email(
            sender=correct_sender,
            recipient=recipient,
            subject=clean_subject,
            body=clean_body,
        )

        # 7. Добавить дату отправки
        email = add_send_date(email)
        email["date"] = email.pop("send_date", "")

        # 8. Замаскировать email отправителя
        login, domain = extract_login_domain(email["sender"])
        email["masked_sender"] = mask_sender_email(login, domain)

        # 9. Создать короткую версию тела письма
        email = add_short_body(email)

        # 10. Сформировать итоговый текст письма
        temp_email = {
            "to": email["recipient"],
            "from": email["sender"],
            "subject": email["subject"],
            "date": email["date"],
            "body": email["body"],
        }
        email["sent_text"] = build_sent_text(temp_email)

        emails.append(email)

    return emails


emails = sender_email(
    recipient_list=["dodo@mail.ru", "user@gmail.com"],
    subject="hi!",
    message="whatsup!",
    sender="qwerty@ya.com",
)

if emails:
    for email in emails:
        print(email["sent_text"])
        print("$" * 50)
else:
    print("valid error")
