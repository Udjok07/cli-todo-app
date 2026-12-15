import json
from datetime import date, datetime

DATA_FILE = "tasks.json"
NEXT_ID = 1

# --- PENYIMPANAN DATA ---
def save_tasks(tasks):
    data = {
        "next_id": NEXT_ID,
        "tasks": tasks
    }

    # menyimpan list tugas ke JSON
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("[SUCCESS] Data berhasil disimpan.")

def load_tasks():
    # akses variabel global
    global NEXT_ID

    # baca file JSON
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

            # mendukung format JSON lama berbentuk List
            if isinstance(data, list):
                tasks = data

                NEXT_ID = max(
                    [task["id"] for task in tasks],
                    default=0
                ) + 1

            # membaca format JSON baru
            elif isinstance(data, dict):
                tasks = data["tasks"]
                NEXT_ID = data["next_id"]

            else:
                print("[ERROR] Format data JSON tidak valid!")
                return None

            return tasks

    # buat file baru, jika file tidak ada
    except FileNotFoundError:
        print("[ERROR] File tidak ditemukan!")
        print("Memuat file baru...")

        NEXT_ID = 1
        save_tasks([])
        return []
    except json.JSONDecodeError:
        print("[ERROR] File JSON rusak atau tidak valid")

        return None

# --- OPERASI TUGAS ---
def add_task(tasks):
    """Menambah Tugas"""
    title = input("Tugas apa yang mau dikerjakan? ").strip()

    # validasi title
    if not title:
        print("[ERROR] Nama tugas tidak boleh kosong.")
        return

    # meminta prioritas tugas
    priority = input("Prioritas tugas (rendah/sedang/tinggi): ").strip().lower()

    if not priority:
        priority = "sedang"

    if priority not in ["rendah", "sedang", "tinggi"]:
        print("[ERROR] Prioritas tidak valid!")
        return

    # meminta deadline tugas
    due_date = input("Deadline Tugas (YYYY-MM-DD): ").strip()
    
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("[ERROR] Format deadline tidak valid!")
            return
    else:
        due_date = None

    # buat ID otomatis
    global NEXT_ID

    task_id = NEXT_ID
    NEXT_ID += 1

    # buat dictionary tugas baru dan masukkan ke list
    new_task = {
        "id": task_id,
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "done": False,
        "created_at": date.today().isoformat()
    }
    tasks.append(new_task)

    # simpan data baru
    save_tasks(tasks)
    print(f"[SUCCESS] Tugas {title} berhasil ditambahkan.")


def show_tasks(tasks):
    """Menampilkan List Tugas"""
    # periksa apakah list kosong
    if not tasks:
        print("[ALERT] Belum ada tugas yang ditambahkan!")
        return

    # tabel daftar tugas
    print("\n=== DAFTAR TUGAS ===")
    print(
        f"{'ID':<4} "
        f"{'Status':<6} "
        f"{'Prioritas':<10} "
        f"{'Deadline':<12} "
        f"Judul"
    )

    # ambil tanggal hari ini
    today = date.today()

    for task in tasks:
        # cek status tugas
        if task["done"]:
            status = "[x]"
        else:
            status = "[ ]"

        # cek ada deadline atau tidak, jika tidak ada kembali "-"
        deadline = task["due_date"] or "-"

        # periksa keterlambatan tugas
        overdue = ""

        if task["due_date"] and not task["done"]:
            due = datetime.strptime(task["due_date"], "%Y-%m-%d").date()

            if due < today:
                overdue = " (TERLAMBAT)"

        print(
            f"{task["id"]:<4} "
            f"{status:<6} "
            f"{task["priority"]:<10} "
            f"{deadline:<12} "
            f"{task["title"]}{overdue}"
        )
    print()


def mark_task_done(tasks):
    """Menandai Tugas yang Sudah Selesai"""
    # minta ID tugas yang akan dihapus
    try:
        task_id = int(input("Masukkan ID tugas yang akan ditandai: "))
    except ValueError:
        print("[ERROR] ID Tugas harus berupa angka!")
        return

    # cari berdasarkan ID
    for task in tasks:
        if task["id"] == task_id:

            # cek apakah tugas sudah selesai
            if task["done"]:
                print("[INFO] Tugas ini sudah selesai.")
                return

            # ubah status tugas
            task["done"] = True

            save_tasks(tasks)
            print(f"[SUCCESS] Tugas {task["title"]} berhasil diselesaikan.")
            return

    # jika ID tidak ditemukan
    print("[FAILED] ID tidak ditemukan")


def delete_tasks(tasks):
    """Menghapus Tugas"""
    # minta ID tugas yang akan dihapus
    try:
        task_id = int(input("Masukkan ID tugas yang ingin dihapus: "))
    except ValueError:
        print("[ERROR] ID Tugas harus berupa angka!")
        return

    # cari posisi ID
    for index, task in enumerate(tasks):
        if task["id"] == task_id:

            # minta konfirmasi
            confirm = input(f"Yakin ingin menghapus {task["title"]}? (y/n): ").strip().lower()

            if confirm == "y":
                # hapus tugas
                tasks.pop(index)

                save_tasks(tasks)
                print("[SUCCESS] Tugas berhasil dihapus.")
            else:
                print("[INFO] Penghapusan dibatalkan!")

            return

    # jika ID tidak ditemukan
    print("[FAILED] ID tidak ditemukan")


def edit_tasks(tasks):
    """Mengedit Informasi Tugas"""
    # minta ID tugas yang akan diedit
    try:
        task_id = int(input("Masukkan ID tugas yang ingin diedit: "))
    except ValueError:
        print("[ERROR] ID Tugas harus berupa angka!")
        return

    # cari ID tugas
    for task in tasks:
        if task["id"] == task_id:
            print(f"\nEdit Tugas: {task["title"]}")
            print("Kosongkan input jika tidak ingin mengubah nilai.")

            # edit judul
            new_title = input("Masukkan nama kegiatan baru: ").strip()

            if new_title:
                task["title"] = new_title

            # edit prioritas
            new_priority = input("Prioritas baru (rendah/sedang/tinggi): ").strip().lower()

            if new_priority:
                if new_priority not in ["rendah", "sedang", "tinggi"]:
                    print("[ERROR] Prioritas tidak valid!")
                    return

                task["priority"] = new_priority

            # edit deadline
            new_due_date = input("Masukkan deadline baru (YYYY-MM-DD): ").strip()

            if new_due_date:
                if new_due_date == "hapus":
                    task["due_date"] = None

                else:
                    try:
                        datetime.strptime(new_due_date, "%Y-%m-%d")
                        task["due_date"] = new_due_date
                    except ValueError:
                        print("[ERROR] Format deadline tidak valid!")
                        return

            save_tasks(tasks)
            print("[SUCCESS] Data berhasil diperbarui!")
            return

    # jika ID tidak ditemukan
    print("[FAILED] ID tidak ditemukan")


# --- MENU INTERAKTIF ---
def show_menu():
    print("\n=== CLI TO-DO APP ===")
    print("1. Tambah Tugas")
    print("2. Lihat Daftar Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Edit Tugas")
    print("0. Keluar")

def main_menu(tasks):
    while True:
        show_menu()

        choice = input("Pilih Menu: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_tasks(tasks)
        elif choice == "5":
            edit_tasks(tasks)
        elif choice == "0":
            print("Terima Kasih telah menggunakan CLI To-Do App")
            break
        else: 
            print("[ERROR] Pilihan tidak tersedia!")

if __name__ == "__main__":
    tasks = load_tasks()
    main_menu(tasks)