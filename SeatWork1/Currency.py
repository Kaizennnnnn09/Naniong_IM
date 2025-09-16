def convert_currency(dollar):
    usd_to_peso = 57.17
    usd_to_yen = 146.67
    peso = dollar * usd_to_peso
    yen = dollar * usd_to_yen
    return peso, yen

dollars = [59, 200, 500]

for d in dollars:
    peso, yen = convert_currency(d)
    print(f"${d} = ₱{peso:,.2f} | ¥{yen:,.2f}")
