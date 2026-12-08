HIGH_BUDGET_THRESHOLD = 10000
MEDIUM_BUDGET_THRESHOLD = 5000


def calculate_metrics(data_items):
    """Обчислює агреговані значення безпечно."""
    if not data_items:
        return 0, 0, 0.0

    valid_items = [
        item for item in data_items
        if isinstance(item, dict) and "value" in item
    ]

    valid_count = len(valid_items)
    if valid_count == 0:
        return 0, 0, 0.0

    total_sum = sum(item["value"] for item in valid_items)
    avg_value = total_sum / valid_count
    return valid_count, total_sum, avg_value


def generate_full_report(data_items=None, report_title="General Report"):
    """Чиста функція створення звіту без помилок."""
    items = data_items if data_items is not None else []
    valid_count, total_sum, avg_value = calculate_metrics(items)

    status = "ВИСОКИЙ БЮДЖЕТ" if total_sum > HIGH_BUDGET_THRESHOLD else "СТАНДАРТНИЙ БЮДЖЕТ"

    return (
        f"========================================\n"
        f"         {report_title.upper()}         \n"
        f"========================================\n"
        f"Всього записів: {valid_count}\n"
        f"Загальна сума: {total_sum} грн\n"
        f"Середнє значення: {avg_value:.2f} грн\n"
        f"Статус: {status}\n"
    )


if __name__ == "__main__":
    sample_data = [{"value": 1200}, {"value": 3500}]
    print(generate_full_report(sample_data, "Звіт продажів"))