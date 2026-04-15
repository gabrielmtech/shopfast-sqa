def calculate_final_price(original_price, coupon, payment):
    validate_payment(payment, original_price)

    if is_black_friday_coupon(coupon):
        return apply_discount(original_price, 50)

    return original_price


def validate_payment(payment, amount):
    if payment["balance"] < amount:
        raise ValueError("Pagamento recusado: saldo insuficiente")


def is_black_friday_coupon(coupon):
    return coupon is not None and coupon.get("code") == "BLACK50"


def apply_discount(price, percentage):
    return price * (1 - percentage / 100)
