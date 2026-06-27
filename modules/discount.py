def format_rupiah(nominal):
    return f"Rp {nominal:,.0f}".replace(",", ".")


def hitung_diskon(member, voucher, total_belanja):

    diskon = 0

    # Diskon Member

    if member == "Silver":
        diskon += 10

    if member == "Gold":
        diskon += 20

    # Diskon Voucher

    if voucher == "Valid":
        diskon += 5

    # Diskon Belanja

    if total_belanja > 200000:
        diskon += 5

    return diskon