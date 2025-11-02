import numpy as np
import matplotlib.pyplot as plt

# Παράμετροι
input_bits = '110101110001110001100011'  # Ακολουθία bits εισόδου
M = 2**3  # Αριθμός συμβόλων M = 2^b όπου b είναι ο αριθμός bits ανά σύμβολο
Ts = 0.01  # Διάρκεια συμβόλου (ρυθμιζόμενη τιμή)
N = 100  # Αριθμός δειγμάτων ανά διάρκεια συμβόλου (ρυθμιζόμενη τιμή)

# Δημιουργία χαρτογράφησης Gray Code για M σύμβολα
def gray_code(n):
    # Υπολογισμός Gray Code για έναν αριθμό
    return n ^ (n >> 1)

def gray_code_mapping(M):
    # Δημιουργία λεξικού με Gray Code χαρτογραφήσεις
    return {gray_code(i): i for i in range(M)}

gray_map = gray_code_mapping(M)

# Χαρτογράφηση bits εισόδου σε σύμβολα
def bits_to_symbols(input_bits, M):
    # Μετατροπή των bits σε σύμβολα με βάση τη χαρτογράφηση Gray Code
    bits_per_symbol = int(np.log2(M))  # Αριθμός bits ανά σύμβολο
    symbols = []
    for i in range(0, len(input_bits), bits_per_symbol):
        bit_chunk = input_bits[i:i+bits_per_symbol]  # Διάσπαση bits σε ομάδες
        decimal_value = int(bit_chunk, 2)  # Μετατροπή ομάδας bits σε δεκαδικό αριθμό
        symbols.append(gray_map[decimal_value])  # Χαρτογράφηση σε σύμβολο
    return symbols

symbols = bits_to_symbols(input_bits, M)

# Δημιουργία πλάτους PAM
beta = 1  # Παράμετρος β
amplitudes = [beta * (2 * m - M + 1) for m in symbols]  # Υπολογισμός πλάτους για κάθε σύμβολο

# Δημιουργία τριγωνικού παλμού
def triangular_pulse(t, Ts):
    # Υπολογισμός του τριγωνικού παλμού
    pulse = np.maximum(1 - np.abs(t / Ts), 0)
    return pulse

# Δημιουργία x(t)
def generate_pam_waveform(amplitudes, Ts, N):
    # Υπολογισμός του PAM σήματος
    t = np.linspace(0, len(amplitudes) * Ts, len(amplitudes) * N, endpoint=False)  # Χρονικές στιγμές
    x_t = np.zeros_like(t)  # Αρχικοποίηση σήματος
    for k, a_k in enumerate(amplitudes):
        t_k = k * Ts  # Χρονική στιγμή για το k-οστό σύμβολο
        pulse = triangular_pulse(t - t_k, Ts)  # Υπολογισμός παλμού
        x_t += a_k * pulse  # Προσθήκη παλμού στο σήμα
    return t, x_t

t, x_t = generate_pam_waveform(amplitudes, Ts, N)

# Γράφημα του PAM σήματος
plt.figure(figsize=(10, 6))
plt.plot(t, x_t, label="PAM Signal")
plt.title("PAM Signal with Triangular Pulses")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.legend() 
plt.show()