import random
from typing import List, Dict, Any

# ===== Data Kuliah Lengkap (Sama seperti sebelumnya) =====
courses = {
"IF2514201": [
        {"kode": "IF2514201", "matkul": "Aljabar Linier dan Geometri", "kelas": "A", "hari": "Kamis", "jam": "13.00-15.30", "ruang": "B103", "kapasitas": 40, "dosen": "Ramadhan Paninggalih"},
        {"kode": "IF2514201", "matkul": "Aljabar Linier dan Geometri", "kelas": "B", "hari": "Rabu", "jam": "13.00-15.30", "ruang": "E307", "kapasitas": 40, "dosen": "Ramadhan Paninggalih"}
    ],
    "IF2514301": [
        {"kode": "IF2514301", "matkul": "Arsitektur Komputer", "kelas": "A", "hari": "Rabu", "jam": "15.50-17.30", "ruang": "E101", "kapasitas": 40, "dosen": "Aninditya Anggari Nuryono"},
        {"kode": "IF2514301", "matkul": "Arsitektur Komputer", "kelas": "B", "hari": "Selasa", "jam": "15.50-17.30", "ruang": "E104", "kapasitas": 60, "dosen": "Riska Kurniyanto Abdullah"},
        {"kode": "IF2514301", "matkul": "Arsitektur Komputer", "kelas": "C", "hari": "Jumat", "jam": "13.00-15.30", "ruang": "E303", "kapasitas": 40, "dosen": "Aninditya Anggari Nuryono"}
    ],
    "IF2514701": [
        {"kode": "IF2514701", "matkul": "Capstone Project", "kelas": "_", "hari": "Kamis", "jam": "13.00-15.30", "ruang": "E102", "kapasitas": 80, "dosen": "Ramadhan Paninggalih"}
    ],
    "IF2514601": [
        {"kode": "IF2514601", "matkul": "Deep Learning", "kelas": "_", "hari": "Selasa", "jam": "10.20-12.00", "ruang": "A308", "kapasitas": 80, "dosen": "Boby Mugi Pratama"}
    ],
    "IF2514501": [
        {"kode": "IF2514501", "matkul": "Desain Web", "kelas": "A", "hari": "Jumat", "jam": "10.20-12.00", "ruang": "E307", "kapasitas": 40, "dosen": "Rizal Kusuma Putra"},
        {"kode": "IF2514501", "matkul": "Desain Web", "kelas": "B", "hari": "Kamis", "jam": "10.20-12.00", "ruang": "B103", "kapasitas": 40, "dosen": "Rizal Kusuma Putra"}
    ],
    "IF2514503": [
        {"kode": "IF2514503", "matkul": "Implementasi dan Pengujian Perangkat Lunak", "kelas": "A", "hari": "Jumat", "jam": "15.50-17.30", "ruang": "E201", "kapasitas": 60, "dosen": "Nur Fajri Azhar"},
        {"kode": "IF2514503", "matkul": "Implementasi dan Pengujian Perangkat Lunak", "kelas": "B", "hari": "Rabu", "jam": "15.50-17.30", "ruang": "E305", "kapasitas": 100, "dosen": "Nur Fajri Azhar"},
        {"kode": "IF2514503", "matkul": "Implementasi dan Pengujian Perangkat Lunak", "kelas": "C", "hari": "Senin", "jam": "15.50-17.30", "ruang": "E305", "kapasitas": 100, "dosen": "Nur Fajri Azhar"}
    ],
    "IF2514502": [
        {"kode": "IF2514502", "matkul": "Interaksi Manusia dan Komputer", "kelas": "A", "hari": "Rabu", "jam": "10.20-12.00", "ruang": "B106", "kapasitas": 40, "dosen": "Nisa Rizqiya Fadhliana"},
        {"kode": "IF2514502", "matkul": "Interaksi Manusia dan Komputer", "kelas": "B", "hari": "Selasa", "jam": "10.20-12.00", "ruang": "B103", "kapasitas": 40, "dosen": "Nisa Rizqiya Fadhliana"},
        {"kode": "IF2514502", "matkul": "Interaksi Manusia dan Komputer", "kelas": "C", "hari": "Senin", "jam": "10.20-12.00", "ruang": "E301", "kapasitas": 60, "dosen": "Nisa Rizqiya Fadhliana"}
    ],
    "IF2515002": [
        {"kode": "IF2515002", "matkul": "Kapita Selekta", "kelas": "_", "hari": "Jumat", "jam": "15.50-17.30", "ruang": "E104", "kapasitas": 60, "dosen": "Nisa Rizqiya Fadhliana"}
    ],
    "IF2515102": [
        {"kode": "IF2515102", "matkul": "Keamanan Siber (Pengayaan)", "kelas": "X", "hari": "Kamis", "jam": "10.20-12.00", "ruang": "E302", "kapasitas": 40, "dosen": "Darmansyah"}
    ],
    "IF2515203": [
        {"kode": "IF2515203", "matkul": "Kecerdasan Web", "kelas": "_", "hari": "Kamis", "jam": "10.20-12.00", "ruang": "E206", "kapasitas": 40, "dosen": "Gusti Ahmad Fanshuri Alfarisy"}
    ],
    "IF2514702": [
        {"kode": "IF2514702", "matkul": "Keprofesian Informatika", "kelas": "A", "hari": "Selasa", "jam": "15.50-17.30", "ruang": "E103", "kapasitas": 40, "dosen": "Nur Fajri Azhar"},
        {"kode": "IF2514702", "matkul": "Keprofesian Informatika", "kelas": "B", "hari": "Kamis", "jam": "15.50-17.30", "ruang": "E307", "kapasitas": 40, "dosen": "Darmansyah"}
    ],
    "IF2516703": [
        {"kode": "IF2516703", "matkul": "Kerja Praktek", "kelas": "_", "hari": "Rabu", "jam": "07.30-09.10", "ruang": "0000", "kapasitas": 40, "dosen": "Nisa Rizqiya Fadhliana"}
    ],
    "IF2514504": [
        {"kode": "IF2514504", "matkul": "Manajemen Basis Data", "kelas": "A", "hari": "Kamis", "jam": "15.50-17.30", "ruang": "E105", "kapasitas": 40, "dosen": "Bowo Nugroho"},
        {"kode": "IF2514504", "matkul": "Manajemen Basis Data", "kelas": "B", "hari": "Senin", "jam": "15.50-17.30", "ruang": "E301", "kapasitas": 60, "dosen": "Bowo Nugroho"},
        {"kode": "IF2514504", "matkul": "Manajemen Basis Data", "kelas": "C", "hari": "Jumat", "jam": "15.50-17.30", "ruang": "E204", "kapasitas": 60, "dosen": "Bowo Nugroho"}
    ],
    "IF2515301": [
        {"kode": "IF2515301", "matkul": "Manajemen Proyek TIK", "kelas": "_", "hari": "Jumat", "jam": "10.20-12.00", "ruang": "B106", "kapasitas": 40, "dosen": "Riska Kurniyanto Abdullah"}
    ],
    "IF2514101": [
        {"kode": "IF2514101", "matkul": "Matematika Diskrit", "kelas": "A", "hari": "Kamis", "jam": "07.30-10.00", "ruang": "E201", "kapasitas": 60, "dosen": "Ramadhan Paninggalih"},
        {"kode": "IF2514101", "matkul": "Matematika Diskrit", "kelas": "B", "hari": "Jumat", "jam": "13.00-15.30", "ruang": "E301", "kapasitas": 60, "dosen": "Ramadhan Paninggalih"}
    ],
    "IF2514506": [
        {"kode": "IF2514506", "matkul": "Pemrograman Fungsional", "kelas": "A", "hari": "Senin", "jam": "13.00-15.30", "ruang": "E305", "kapasitas": 100, "dosen": "Gusti Ahmad Fanshuri Alfarisy"},
        {"kode": "IF2514506", "matkul": "Pemrograman Fungsional", "kelas": "B", "hari": "Kamis", "jam": "07.30-10.00", "ruang": "E204", "kapasitas": 60, "dosen": "Gusti Ahmad Fanshuri Alfarisy"}
    ],
    "IF2515206": [
        {"kode": "IF2515206", "matkul": "Pemrosesan Bahasa Alami", "kelas": "_", "hari": "Selasa", "jam": "10.20-12.00", "ruang": "E103", "kapasitas": 40, "dosen": "Bima Prihasto"}
    ],
    "IF2514102": [
        {"kode": "IF2514102", "matkul": "Pengantar Informatika", "kelas": "A", "hari": "Rabu", "jam": "10.20-12.00", "ruang": "E206", "kapasitas": 40, "dosen": "Muchammad Chandra Cahyo Utomo"},
        {"kode": "IF2514102", "matkul": "Pengantar Informatika", "kelas": "B", "hari": "Senin", "jam": "10.20-12.00", "ruang": "E202", "kapasitas": 80, "dosen": "Muchammad Chandra Cahyo Utomo"}
    ],
    "IF2514302": [
        {"kode": "IF2514302", "matkul": "Pengantar Kecerdasan Artifisial", "kelas": "A", "hari": "Senin", "jam": "07.30-10.00", "ruang": "E307", "kapasitas": 40, "dosen": "Bima Prihasto"},
        {"kode": "IF2514302", "matkul": "Pengantar Kecerdasan Artifisial", "kelas": "B", "hari": "Rabu", "jam": "07.30-10.00", "ruang": "B103", "kapasitas": 40, "dosen": "Gusti Ahmad Fanshuri Alfarisy"},
        {"kode": "IF2514302", "matkul": "Pengantar Kecerdasan Artifisial", "kelas": "C", "hari": "Senin", "jam": "10.20-12.00", "ruang": "E205", "kapasitas": 80, "dosen": "Bima Prihasto"}
    ],
    "IF2514704": [
        {"kode": "IF2514704", "matkul": "Pengembangan Aplikasi Perangkat Bergerak", "kelas": "A", "hari": "Senin", "jam": "07.30-10.00", "ruang": "F103", "kapasitas": 40, "dosen": "Rizal Kusuma Putra"},
        {"kode": "IF2514704", "matkul": "Pengembangan Aplikasi Perangkat Bergerak", "kelas": "B", "hari": "Jumat", "jam": "13.00-15.30", "ruang": "B103", "kapasitas": 40, "dosen": "Rizal Kusuma Putra"}
    ],
    "IF2514505": [
        {"kode": "IF2514505", "matkul": "Pengolahan Citra Digital", "kelas": "A", "hari": "Selasa", "jam": "13.00-15.30", "ruang": "E305", "kapasitas": 100, "dosen": "Rizky Amelia"},
        {"kode": "IF2514505", "matkul": "Pengolahan Citra Digital", "kelas": "B", "hari": "Rabu", "jam": "13.00-15.30", "ruang": "E306", "kapasitas": 40, "dosen": "Rizky Amelia"}
    ],
    "IF2517801": [
        {"kode": "IF2517801", "matkul": "Proposal Tugas Akhir", "kelas": "_", "hari": "Selasa", "jam": "15.50-17.30", "ruang": "E304", "kapasitas": 40, "dosen": "Nisa Rizqiya Fadhliana"}
    ],
    "IF2515403": [
        {"kode": "IF2515403", "matkul": "Sains Data (Pengayaan)", "kelas": "X", "hari": "Selasa", "jam": "10.20-12.00", "ruang": "E306", "kapasitas": 40, "dosen": "Ramadhan Paninggalih"},
        {"kode": "IF2515403", "matkul": "Sains Data (Pengayaan)", "kelas": "X", "hari": "Rabu", "jam": "15.50-17.30", "ruang": "E105", "kapasitas": 40, "dosen": "Ramadhan Paninggalih"}
    ],
    "IF2514103": [
        {"kode": "IF2514103", "matkul": "Sistem Digital", "kelas": "A", "hari": "Rabu", "jam": "13.00-15.30", "ruang": "E101", "kapasitas": 40, "dosen": "Boby Mugi Pratama"},
        {"kode": "IF2514103", "matkul": "Sistem Digital", "kelas": "B", "hari": "Kamis", "jam": "07.30-10.00", "ruang": "E303", "kapasitas": 40, "dosen": "Boby Mugi Pratama"},
        {"kode": "IF2514103", "matkul": "Sistem Digital", "kelas": "C", "hari": "Kamis", "jam": "10.20-12.00", "ruang": "B102", "kapasitas": 40, "dosen": "Boby Mugi Pratama"}
    ],
    "IF2514303": [
        {"kode": "IF2514303", "matkul": "Sistem Operasi", "kelas": "A", "hari": "Senin", "jam": "13.00-15.30", "ruang": "E103", "kapasitas": 40, "dosen": "Darmansyah"},
        {"kode": "IF2514303", "matkul": "Sistem Operasi", "kelas": "B", "hari": "Senin", "jam": "07.30-10.00", "ruang": "B103", "kapasitas": 40, "dosen": "Darmansyah"},
        {"kode": "IF2514303", "matkul": "Sistem Operasi", "kelas": "C", "hari": "Kamis", "jam": "13.00-15.30", "ruang": "E205", "kapasitas": 80, "dosen": "Darmansyah"}
    ],
    "IF2514604": [
        {"kode": "IF2514604", "matkul": "Sistem Paralel dan Terdistribusi", "kelas": "A", "hari": "Jumat", "jam": "13.00-15.30", "ruang": "E103", "kapasitas": 40, "dosen": "Riska Kurniyanto Abdullah"},
        {"kode": "IF2514604", "matkul": "Sistem Paralel dan Terdistribusi", "kelas": "B", "hari": "Rabu", "jam": "13.00-15.30", "ruang": "B103", "kapasitas": 40, "dosen": "Riska Kurniyanto Abdullah"}
    ],
    "IF2514305": [
        {"kode": "IF2514305", "matkul": "Struktur Data", "kelas": "A", "hari": "Rabu", "jam": "07.30-10.00", "ruang": "E305", "kapasitas": 100, "dosen": "Muchammad Chandra Cahyo Utomo"},
        {"kode": "IF2514305", "matkul": "Struktur Data", "kelas": "B", "hari": "Kamis", "jam": "07.30-10.00", "ruang": "E202", "kapasitas": 80, "dosen": "Muchammad Chandra Cahyo Utomo"},
        {"kode": "IF2514305", "matkul": "Struktur Data", "kelas": "C", "hari": "Rabu", "jam": "15.50-17.30", "ruang": "A308", "kapasitas": 80, "dosen": "Bowo Nugroho"}
    ],
    "IF2517802": [
        {"kode": "IF2517802", "matkul": "Tugas Akhir", "kelas": "_", "hari": "Jumat", "jam": "07.30-09.10", "ruang": "A105", "kapasitas": 80, "dosen": "Nisa Rizqiya Fadhliana"}
    ],
    "IF2515404": [
        {"kode": "IF2515404", "matkul": "Visi Komputer", "kelas": "_", "hari": "Selasa", "jam": "10.20-12.00", "ruang": "E307", "kapasitas": 40, "dosen": "Rizky Amelia"}
    ]
}

# Urutan jam lengkap untuk sorting (Termasuk jam 2.5 jam dan jam khusus Jumat)
# Menggantikan list 'jam_order' yang tidak lengkap dari kode Anda.
JAM_ORDER_ALL = [
    "07.30-10.00", "07.30-09.10", # Sesi Pagi Awal
    "10.20-12.00", # Sesi Pagi Akhir
    "13.00-15.30", # Sesi Siang Awal
    "15.50-17.30"  # Sesi Siang Akhir
]

# Helper function for safe sorting
def get_jam_index(jam: str) -> int:
    """Mendapatkan indeks jam untuk sorting. Mengembalikan indeks tertinggi jika tidak cocok."""
    try:
        return JAM_ORDER_ALL.index(jam)
    except ValueError:
        return len(JAM_ORDER_ALL) # Nilai tertinggi untuk jadwal tak dikenal

# ===== Inisialisasi, Crossover, Mutasi (Sama dengan kode Anda) =====

def create_individual(course_data: Dict) -> List[Dict]:
    return [random.choice(classes) for classes in course_data.values()]

def create_population(course_data: Dict, size: int = 30) -> List[List[Dict]]:
    return [create_individual(course_data) for _ in range(size)]

def crossover(parent1: List[Dict], parent2: List[Dict]) -> tuple[List[Dict], List[Dict]]:
    if len(parent1) < 2: return parent1, parent2
    point = random.randint(1, len(parent1) - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2

def mutate(individual: List[Dict], course_data: Dict, mutation_rate: float = 0.1) -> List[Dict]:
    course_keys = list(course_data.keys())
    for i in range(len(individual)):
        if random.random() < mutation_rate:
            matkul_key = course_keys[i]
            individual[i] = random.choice(course_data[matkul_key])
    return individual

# ===== Fitness Function (DIPERBAIKI DENGAN 3 SET TERPISAH) =====
def calculate_penalty(individual: List[Dict]) -> int:
    penalty = 0
    # Key: (Hari, Jam) -> Value: Set of Dosen/Ruangan/Kelas
    ruang_usage = {} 
    dosen_usage = {} 
    kelas_usage = {} 

    for course in individual:
        jam_norm = course["jam"]
        hari = course["hari"]
        time_key = (hari, jam_norm) 

        ruang_usage.setdefault(time_key, set())
        dosen_usage.setdefault(time_key, set())
        kelas_usage.setdefault(time_key, set())
        
        ruang = course["ruang"]
        dosen = course["dosen"]
        kelas = course["kelas"]

        # HARD CONSTRAINT: Konflik di slot yang sama (10 poin)
        
        # 1. Konflik Ruangan
        if ruang in ruang_usage[time_key] and ruang != "0000": 
            penalty += 10
            
        # 2. Konflik Dosen
        if dosen in dosen_usage[time_key]: 
            penalty += 10
            
        # 3. Konflik Kelas (Asumsi: A, B, C, dst adalah kelompok mahasiswa yang sama)
        if kelas not in ["_", "X"]: 
            if kelas in kelas_usage[time_key]:
                penalty += 10
            kelas_usage[time_key].add(kelas)
        
        # Soft Constraint Kapasitas (5 poin) - sesuai kode Anda
        if course["kapasitas"] > 60 and course["ruang"] in ["E101", "E102", "E103", "E104"]:
             penalty += 5

        # Tambahkan penggunaan ke set
        ruang_usage[time_key].add(ruang)
        dosen_usage[time_key].add(dosen)

    return penalty

# ===== Seleksi: Roulette Wheel =====
def selection(population: List[List[Dict]]) -> List[List[Dict]]:
    fitness = [1 / (1 + calculate_penalty(ind)) for ind in population]
    total_fitness = sum(fitness)
    # Handle kasus total fitness nol
    if total_fitness == 0:
        weights = [1.0] * len(population)
    else:
        weights = [f / total_fitness for f in fitness]
        
    return random.choices(population, weights=weights, k=2)

# ===== Print Jadwal (DIPERBAIKI) =====
def print_schedule(solution: List[Dict]):
    print("\n=== JADWAL KULIAH HASIL OPTIMASI ===")
    
    jadwal_terurut = {}
    for course in solution:
        day = course["hari"]
        if day not in jadwal_terurut:
            jadwal_terurut[day] = []
        jadwal_terurut[day].append(course)

    days = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
    
    for day in days:
        print(f"\n--- {day.upper()} ---")
        if day in jadwal_terurut:
            # Menggunakan get_jam_index untuk sorting yang aman
            day_schedule = sorted(jadwal_terurut[day], key=lambda x: get_jam_index(x["jam"]))
            
            for i, course in enumerate(day_schedule, 1):
                print(f"Sesi {i} ({course['jam']}): [{course['kode']}] {course['matkul']} ({course['kelas']}) | "
                      f"Dosen : {course['dosen']} | Ruang : {course['ruang']} | Kapasitas : {course['kapasitas']}")
        else:
            print("Tidak ada kuliah.")

# ===== Genetic Algorithm =====
def genetic_algorithm(generations: int = 50, pop_size: int = 30):
    population = create_population(courses, pop_size)
    best_ind = None
    best_penalty = float("inf")
    
    for gen in range(1, generations + 1):
        # 1. Elitism: Dapatkan individu terbaik dari generasi sebelumnya
        current_best_ind = min(population, key=calculate_penalty).copy()
        
        # Lacak penalti terbaik
        current_best_penalty = calculate_penalty(current_best_ind)
        if current_best_penalty < best_penalty:
            best_penalty = current_best_penalty
            best_ind = current_best_ind.copy()

        print(f"Generasi {gen}: Best penalty = {best_penalty}")

        if best_penalty == 0:
            print(f"\nSolusi Sempurna ditemukan di generasi {gen}.")
            return best_ind

        # 2. REPRODUKSI
        new_pop = [best_ind.copy()] # Elitism (pertahankan yang terbaik)
        
        while len(new_pop) < pop_size:
            # Seleksi menggunakan Roulette Wheel
            parent1, parent2 = selection(population)
            
            # Crossover
            child1, child2 = crossover(parent1, parent2)
            
            # Mutasi
            new_pop.append(mutate(child1, courses))
            new_pop.append(mutate(child2, courses))
        
        population = new_pop[:pop_size]

    print("\n=== SOLUSI TERBAIK (Setelah 50 Generasi) ===")
    return best_ind


# ===== RUN PERBAIKAN =====
if __name__ == "__main__":
    best_schedule = genetic_algorithm(generations=100, pop_size=30)
    print_schedule(best_schedule)
    print(f"\nPenalti Akhir: {calculate_penalty(best_schedule)}")