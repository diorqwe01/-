from logic import analyze_text


def main():
    print("=" * 40)
    print("       АНАЛИЗАТОР ТЕКСТА")
    print("=" * 40)

    text = input("Введите текст для анализа: ")

    try:
        result = analyze_text(text)

        print("\nРЕЗУЛЬТАТ АНАЛИЗА")
        print("-" * 40)

        print("Количество слов:", result["words"])
        print("Количество символов без пробелов:",
              result["characters"])

        print("\nЧастота повторения слов:")

        for word, count in result["frequency"].items():
            print(f"{word}: {count}")

        print("\nАнализ успешно завершён!")

    except (ValueError, TypeError) as error:
        print("\nОшибка:", error)


if __name__ == "__main__":
    main()
