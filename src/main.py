def solve_fcfs(num_users, max_bandwidth, user_profiles, user_requests):
    """
    Simulasi FCFS (First-Come, First-Served):
    Mengalokasikan resolusi berdasarkan urutan kedatangan (User 1 sampai 4).
    Jika bandwidth habis, otomatis jatuh ke opsi terendah yang muat, atau Stall (Indeks 0).
    """
    allocated_bandwidth = 0
    global_qoe = 0
    selected_options = []

    for i in range(num_users):
        options = user_profiles[i]
        requested_idx = user_requests[i]
        
        # Default: Opsi Stall / Dropped (Indeks 0) jika benar-benar tidak muat
        chosen_option = options[0]
        
        # Cek dari request tertinggi ke bawah mana yang bandwidth-nya muat
        for idx in range(requested_idx, -1, -1):
            weight, profit, name = options[idx]
            if allocated_bandwidth + weight <= max_bandwidth:
                chosen_option = options[idx]
                break
                
        weight, profit, name = chosen_option
        allocated_bandwidth += weight
        global_qoe += profit
        selected_options.append(chosen_option)
        
    return global_qoe, selected_options


def solve_greedy(num_users, max_bandwidth, user_profiles, user_requests):
    """
    Simulasi Greedy Jaringan:
    Mengurutkan user berdasarkan urutan kedatangan/prioritas, lalu mengambil 
    opsi terbaik yang diminta selama sisa kapasitas bandwidth masih mencukupi.
    """
    allocated_bandwidth = 0
    global_qoe = 0
    selected_options = [None] * num_users
    
    # Memproses alokasi berdasarkan urutan prioritas request terbesar/pertama
    for i in range(num_users):
        options = user_profiles[i]
        requested_idx = user_requests[i]
        chosen = options[0]  # Default ke Stall jika bandwidth habis
        
        # Ambil opsi tertinggi yang diminta selama bandwidth masih muat
        for idx in range(requested_idx, -1, -1):
            weight, profit, name = options[idx]
            if allocated_bandwidth + weight <= max_bandwidth:
                chosen = options[idx]
                break
                
        weight, profit, name = chosen
        allocated_bandwidth += weight
        global_qoe += profit
        selected_options[i] = chosen
        
    return global_qoe, selected_options


def solve_dp_mckp(num_users, max_bandwidth, user_profiles):
    """
    Simulasi Dynamic Programming (MCKP):
    Menggunakan tabel tabulasi bottom-up untuk menjamin solusi optimal global.
    """
    dp = [[-1 for _ in range(max_bandwidth + 1)] for _ in range(num_users + 1)]
    
    for k in range(max_bandwidth + 1):
        dp[0][k] = 0

    # tabulation
    for i in range(1, num_users + 1):
        current_user_options = user_profiles[i - 1]
        for k in range(max_bandwidth + 1):
            max_qoe = -1
            for option in current_user_options:
                weight, profit, name = option
                if k >= weight and dp[i - 1][k - weight] != -1:
                    current_qoe = dp[i - 1][k - weight] + profit
                    if current_qoe > max_qoe:
                        max_qoe = current_qoe
            dp[i][k] = max_qoe

    selected_options = []
    current_w = max_bandwidth

    # backtracking-nya    
    for i in range(num_users, 0, -1):
        current_user_options = user_profiles[i - 1]
        chosen_for_this_user = None
        
        for option in current_user_options:
            weight, profit, name = option
            if current_w >= weight and dp[i - 1][current_w - weight] != -1:
                if dp[i][current_w] == dp[i - 1][current_w - weight] + profit:
                    chosen_for_this_user = option
                    current_w -= weight
                    break
        selected_options.append(chosen_for_this_user)
    
    selected_options.reverse()
    max_global_qoe = dp[num_users][max_bandwidth]
    return max_global_qoe, selected_options


# main
MAX_EGRESS_BANDWIDTH = 20  
NUM_ACTIVE_USERS = 4       

STANDARD_VIDEO_PROFILES = [
    (0, 0, "Stall / Dropped"), # Indeks 0 (Dummy Item)
    (1, 1, "360p"),             # Indeks 1
    (3, 2, "720p"),             # Indeks 2
    (5, 4, "1080p"),            # Indeks 3
    (15, 7, "4K")               # Indeks 4
]

SIMULATION_DATA = [STANDARD_VIDEO_PROFILES for _ in range(NUM_ACTIVE_USERS)]

USER_INITIAL_REQUESTS = [4, 4, 4, 4] 

print("=" * 70)
print("     EDGE CDN VIDEO STREAMING BANDWIDTH ALLOCATION SIMULATION")
print("=" * 70)
print(f"Kapasitas Maksimal Jaringan : {MAX_EGRESS_BANDWIDTH} Mbps")
print(f"Total Sesi User Bersamaan   : {NUM_ACTIVE_USERS} Sesi aktif\n")

print("-" * 70)
print("DAFTAR PERMINTAAN AWAL USER (Kondisi Egois / Decentralized ABR)")
print("-" * 70)
for i in range(NUM_ACTIVE_USERS):
    req_profile = STANDARD_VIDEO_PROFILES[USER_INITIAL_REQUESTS[i]]
    print(f"   -> User {i+1} Meminta: {req_profile[2]} (Butuh {req_profile[0]} Mbps, Ekspektasi QoE: {req_profile[1]})")
print(f"   * Total Bandwidth yang Diminta Semua User: {15 * 4} Mbps (Melebihi Batas Kritis 20 Mbps!)\n")

# 1. Jalankan Simulasi FCFS
qoe_fcfs, alloc_fcfs = solve_fcfs(NUM_ACTIVE_USERS, MAX_EGRESS_BANDWIDTH, SIMULATION_DATA, USER_INITIAL_REQUESTS)
print("-" * 70)
print(f"1. HASIL ALOKASI METODE FCFS (Global QoE: Z = {qoe_fcfs})")
print("-" * 70)
for idx, res in enumerate(alloc_fcfs):
    print(f"   -> User {idx+1}: Dialokasikan ke -> {res[2]} (Konsumsi: {res[0]} Mbps, Realisasi QoE: {res[1]})")

# 2. Jalankan Simulasi Greedy
qoe_greedy, alloc_greedy = solve_greedy(NUM_ACTIVE_USERS, MAX_EGRESS_BANDWIDTH, SIMULATION_DATA, USER_INITIAL_REQUESTS)
print("\n" + "-" * 70)
print(f"2. HASIL ALOKASI METODE GREEDY (Global QoE: Z = {qoe_greedy})")
print("-" * 70)
for idx, res in enumerate(alloc_greedy):
    print(f"   -> User {idx+1}: Dialokasikan ke -> {res[2]} (Konsumsi: {res[0]} Mbps, Realisasi QoE: {res[1]})")

# 3. Jalankan Simulasi Dynamic Programming (DP-MCKP)
qoe_dp, alloc_dp = solve_dp_mckp(NUM_ACTIVE_USERS, MAX_EGRESS_BANDWIDTH, SIMULATION_DATA)
print("\n" + "-" * 70)
print(f"3. HASIL ALOKASI METODE PROPOSED DP-MCKP (Global QoE: Z = {qoe_dp})")
print("-" * 70)
for idx, res in enumerate(alloc_dp):
    print(f"   -> User {idx+1}: Dialokasikan ke -> {res[2]} (Konsumsi: {res[0]} Mbps, Realisasi QoE: {res[1]})")
print("=" * 70)
