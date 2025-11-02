import numpy as np
import matplotlib.pyplot as plt

# Παράμετροι
Ts = 0.01  # Διάρκεια συμβόλου
N = 100    # Αριθμός δειγμάτων ανά σύμβολο
beta = 1   # Συντελεστής κλίμακας
M = 8      # Αριθμός συμβόλων (2^3)

# Δημιουργία τριγωνικού παλμού p(t)
def triangular_pulse(t, Ts):
    # Υπολογισμός του τριγωνικού παλμού
    return np.maximum(1 - np.abs(t / Ts), 0)

# Δημιουργία χρόνου για τον τριγωνικό παλμό
t = np.linspace(-2 * Ts, 2 * Ts, N)
p_t = triangular_pulse(t, Ts)

# Υπολογισμός του αναλυτικού P(f) (Μετασχηματισμός Fourier του p(t))
f = np.linspace(-1 / Ts, 1 / Ts, N)
P_f_analytical = Ts * (np.sinc(f * Ts)**2)

# Υπολογισμός του P(f) αριθμητικά μέσω FFT
P_f_numerical = np.fft.fftshift(np.abs(np.fft.fft(p_t, N))**2)
frequencies = np.fft.fftshift(np.fft.fftfreq(N, d=(t[1] - t[0])))

# Υπολογισμός της μέσης τιμής του τετραγώνου των συντελεστών a_k
symbols = np.arange(M)  # Δημιουργία των συμβόλων
amplitudes = beta * (2 * symbols - M + 1)  # Υπολογισμός των τιμών πλάτους
E_ak2 = np.mean(amplitudes**2)  # Υπολογισμός της μέσης ενέργειας των συντελεστών

# Υπολογισμός του S_X(f)
S_X_f = (E_ak2 / Ts) * np.abs(P_f_analytical)**2

# Γράφημα P(f) - Σύγκριση Αναλυτικής και Αριθμητικής Λύσης
plt.figure(figsize=(10, 6))
plt.plot(frequencies, P_f_numerical / max(P_f_numerical), label="Numerical P(f)", linestyle="--")
plt.plot(f, P_f_analytical / max(P_f_analytical), label="Analytical P(f)")
plt.title("Power Spectrum P(f)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Normalized Amplitude")
plt.legend()
plt.grid()
plt.show()

# Γράφημα S_X(f)
plt.figure(figsize=(10, 6))
plt.plot(f, S_X_f, label="S_X(f)")
plt.title("Power Spectral Density S_X(f)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()
plt.show()


######################################################
# Παράμετροι συστήματος
input_bits = '110101110001110001100011'  # Ακολουθία bits εισόδου
M = 256  # Αριθμός συμβόλων (M = 256 όπως ζητείται)
bits_per_symbol = int(np.log2(M))  # bits ανά σύμβολο
symbol_rate = 1e9 / bits_per_symbol  # ρυθμός συμβόλων για 1Gbit/s
Ts = 1 / symbol_rate  # Διάρκεια συμβόλου
N = 100  # Αριθμός δειγμάτων ανά σύμβολο


# Δημιουργία Gray code mapping
def gray_code(n):
    return n ^ (n >> 1)


def gray_code_mapping(M):
    return {gray_code(i): i for i in range(M)}


# Μετατροπή bits σε σύμβολα
def bits_to_symbols(input_bits, M):
    bits_per_symbol = int(np.log2(M))
    gray_map = gray_code_mapping(M)
    symbols = []

    # Συμπλήρωση με μηδενικά αν χρειάζεται
    padding = len(input_bits) % bits_per_symbol
    if padding:
        input_bits = input_bits + '0' * (bits_per_symbol - padding)

    # Μετατροπή σε σύμβολα
    for i in range(0, len(input_bits), bits_per_symbol):
        bit_chunk = input_bits[i:i + bits_per_symbol]
        decimal_value = int(bit_chunk, 2)
        symbols.append(gray_map[decimal_value])

    return symbols


# Δημιουργία τριγωνικού παλμού
def triangular_pulse(t, Ts):
    return np.maximum(1 - np.abs(t / (Ts / 2)), 0)

'''
# Δημιουργία PAM σήματος
def generate_pam_signal(symbols, Ts, N, M):
    beta = 1
    # Υπολογισμός πλατών PAM
    amplitudes = [beta * (2 * m - M + 1) for m in symbols]

    # Δημιουργία χρονικού άξονα
    t = np.linspace(0, len(symbols) * Ts, len(symbols) * N, endpoint=False)
    x_t = np.zeros_like(t)

    # Δημιουργία σήματος
    for k, a_k in enumerate(amplitudes):
        t_k = k * Ts
        pulse = triangular_pulse(t - t_k, Ts)
        x_t += a_k * pulse

    return t, x_t
'''

# Modify generate_pam_signal function to normalize amplitudes
def generate_pam_signal(symbols, Ts, N, M):
    beta = 1
    # Calculate raw amplitudes
    raw_amplitudes = [beta * (2 * m - M + 1) for m in symbols]

    # Normalize to Amax = 1
    max_possible_amp = beta * (M - 1)
    amplitudes = [amp / max_possible_amp for amp in raw_amplitudes]

    # Δημιουργία χρονικού άξονα
    t = np.linspace(0, len(symbols) * Ts, len(symbols) * N, endpoint=False)
    x_t = np.zeros_like(t)

    # Δημιουργία σήματος
    for k, a_k in enumerate(amplitudes):
        t_k = k * Ts
        pulse = triangular_pulse(t - t_k, Ts)
        x_t += a_k * pulse

    return t, x_t

symbols = bits_to_symbols(input_bits, M)

# Δημιουργία PAM σήματος
t, x_t = generate_pam_signal(symbols, Ts, N, M)

plt.figure(figsize=(12, 6))
plt.plot(t, x_t, 'b-', label='PAM Signal')
plt.axhline(y=1, color='r', linestyle='--', label='Amax')
plt.axhline(y=-1, color='r', linestyle='--')
plt.title(f'PAM Signal (M={M}, Bit Rate=1Gbps)')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.legend()
plt.show()

'''# Γραφική παράσταση
plt.figure(figsize=(12, 6))
plt.plot(t, x_t, 'b-', label='PAM Signal')
plt.title(f'PAM Signal (M={M}, Bit Rate=1Gbps)')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.legend()
plt.show()'''

# Εκτύπωση παραμέτρων
print(f"Symbol Duration (Ts): {Ts:.2e} seconds")
print(f"Bits per symbol: {bits_per_symbol}")
print(f"Symbol rate: {symbol_rate:.2e} symbols/second")

'''
# ... existing code ...

# Modify generate_pam_signal function to normalize amplitudes
def generate_pam_signal(symbols, Ts, N, M):
    beta = 1
    # Calculate raw amplitudes
    raw_amplitudes = [beta * (2 * m - M + 1) for m in symbols]

    # Normalize to Amax = 1
    max_possible_amp = beta * (M - 1)
    amplitudes = [amp / max_possible_amp for amp in raw_amplitudes]

    # Δημιουργία χρονικού άξονα
    t = np.linspace(0, len(symbols) * Ts, len(symbols) * N, endpoint=False)
    x_t = np.zeros_like(t)

    # Δημιουργία σήματος
    for k, a_k in enumerate(amplitudes):
        t_k = k * Ts
        pulse = triangular_pulse(t - t_k, Ts)
        x_t += a_k * pulse

    return t, x_t


# ... existing code ...

# Modify plotting section
plt.figure(figsize=(12, 6))
plt.plot(t, x_t, 'b-', label='PAM Signal')
plt.axhline(y=1, color='r', linestyle='--', label='Amax')
plt.axhline(y=-1, color='r', linestyle='--')
plt.title(f'PAM Signal (M={M}, Bit Rate=1Gbps)')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.legend()
plt.show()

# ... existing code ...'''