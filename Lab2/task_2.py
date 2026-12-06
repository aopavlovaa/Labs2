salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

# TODO Рассчитайте подушку безопасности, чтобы протянуть 10 месяцев без долгов
total_needed_for_spend = 0
current_spend = spend
for i in range(months):
    total_needed_for_spend += current_spend
    current_spend = current_spend * (1 + increase)
total_salary = salary * months
money_capital = max(0, total_needed_for_spend - total_salary)

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", round(money_capital))

