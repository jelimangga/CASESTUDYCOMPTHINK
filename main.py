from logic import calculate_summary, check_budget_warnings, group_expenses_by_category
from models import Wallet, format_currency


def read_positive_float(prompt: str) -> float:
    """Read a positive decimal number from input and retry on invalid values."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Input harus berupa angka. Coba lagi.")
            continue

        if value <= 0:
            print("Nilai harus lebih besar dari 0. Coba lagi.")
            continue

        return value


def read_non_empty_text(prompt: str) -> str:
    """Read a non-empty string from input and retry if blank."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Input tidak boleh kosong. Coba lagi.")


def print_summary(wallet: Wallet, month: str = "") -> None:
    """Display summary, category breakdown, and budget warnings for a month or all time."""
    label = month.strip() if month.strip() else "Semua Waktu"
    income, expense, balance = calculate_summary(wallet, month)

    print(f"\n=== RINGKASAN KEUANGAN ({label}) ===")
    print(f"Pemilik          : {wallet.owner}")
    if not month.strip():
        print(f"Saldo Awal       : {format_currency(wallet.initial_balance)}")
    print(f"Total Pemasukan  : {format_currency(income)}")
    print(f"Total Pengeluaran: {format_currency(expense)}")
    print(
        f"{'Saldo Saat Ini' if not month.strip() else 'Selisih Bulan'}   : {format_currency(balance)}"
    )

    by_cat = group_expenses_by_category(wallet.transactions, month)
    print("\n--- Pengeluaran per Kategori ---")
    if not by_cat:
        print("Belum ada data pengeluaran.")
    else:
        for category, amount in by_cat.items():
            print(f"{category:<16} : {format_currency(amount):>14}")

    warnings = check_budget_warnings(wallet, month)
    print("\n--- Status Budget ---")
    for category, spent, limit, status in warnings:
        print(
            f"{category:<16} | Terpakai: {format_currency(spent):>14} | "
            f"Limit: {format_currency(limit):>14} | {status}"
        )


def print_transactions(wallet: Wallet) -> None:
    """Display all recorded transactions."""
    print("\n=== DAFTAR TRANSAKSI ===")
    if not wallet.transactions:
        print("Belum ada transaksi tercatat.")
        return

    for tx in wallet.transactions:
        print(tx.format_row())


def main() -> None:
    """Run the main CLI menu for Personal Expense Tracker."""
    print("=== PERSONAL EXPENSE TRACKER ===")
    owner_name = read_non_empty_text("Masukkan nama pemilik wallet: ")
    wallet = Wallet(owner=owner_name, initial_balance=0.0)

    while True:
        print("\nMenu:")
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Atur Budget Kategori")
        print("4. Lihat Semua Transaksi")
        print("5. Lihat Ringkasan Bulanan & Peringatan Budget")
        print("0. Keluar")

        choice = input("Pilih menu (0-5): ").strip()

        match choice:
            case "1":
                category = read_non_empty_text("Kategori pemasukan (mis. Gaji, Bonus): ")
                amount = read_positive_float("Nominal pemasukan: ")
                note = input("Catatan (opsional): ").strip()
                date = input("Tanggal YYYY-MM-DD (kosongkan untuk hari ini): ").strip()
                tx = wallet.add_transaction("income", category, amount, note, date)
                print(f"Pemasukan tersimpan: {tx.format_row()}")

            case "2":
                category = read_non_empty_text("Kategori pengeluaran (mis. Makan, Transport): ")
                amount = read_positive_float("Nominal pengeluaran: ")
                note = input("Catatan (opsional): ").strip()
                date = input("Tanggal YYYY-MM-DD (kosongkan untuk hari ini): ").strip()
                tx = wallet.add_transaction("expense", category, amount, note, date)
                print(f"Pengeluaran tersimpan: {tx.format_row()}")

            case "3":
                category = read_non_empty_text("Nama kategori budget: ")
                limit = read_positive_float("Batas budget kategori: ")
                wallet.set_category_limit(category, limit)
                print(f"Budget untuk '{category.title()}' diatur ke {format_currency(limit)}.")

            case "4":
                print_transactions(wallet)

            case "5":
                month = input("Masukkan bulan YYYY-MM (kosongkan untuk semua waktu): ").strip()
                print_summary(wallet, month)

            case "0":
                print("Terima kasih telah menggunakan Personal Expense Tracker.")
                break

            case _:
                print("Pilihan menu tidak valid. Masukkan angka 0 sampai 5.")


if __name__ == "__main__":
    main()