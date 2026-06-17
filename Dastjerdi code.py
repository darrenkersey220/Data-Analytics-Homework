import numpy as np
import matplotlib.pyplot as plt

#Question 1

#Sampling rate
fs = 500  # Hz

#Duration variables
dur_1s = 1
dur_1min = 60

#Time arrays
t_1s = np.arange(0, dur_1s, 1/fs)
t_1min = np.arange(0, dur_1min, 1/fs)

freqs = [2, 4, 8, 16, 32]
A = 1.0
noise_std = 0.5  # adjust to taste

#Builds the composite signal for a given time array
def make_signal(t):
    x = np.zeros_like(t)
    for f in freqs:
        x += A * np.sin(2 * np.pi * f * t)
    x += noise_std * np.random.randn(len(t))
    return x

#Generates the two signals
x_1s = make_signal(t_1s)
x_1min = make_signal(t_1min)

# Plot 1 second
plt.figure()
plt.plot(t_1s, x_1s)
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.title('Signal (1 second)')
plt.grid(True)

# Plot 1 minute (maybe zoom in or downsample for visibility)
plt.figure()
plt.plot(t_1min, x_1min)
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.title('Signal (1 minute)')
plt.grid(True)

plt.show()

#Question 2: The process of generating the signal is stationary and linear.

# Question 3

# Computes and plots the power spectrum of signal x.
def plot_power_spectrum(x, fs, title='Power spectrum'):
    N = len(x)
    X = np.fft.fft(x)
    freqs = np.fft.fftfreq(N, d=1/fs)

    # One-sided
    idx = np.where(freqs >= 0)
    freqs_pos = freqs[idx]
    X_pos = X[idx]

    P = (np.abs(X_pos) ** 2) / N**2  # power

    plt.figure()
    plt.plot(freqs_pos, P)
    plt.xlim(0, 50)  # focus around your frequencies
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Power')
    plt.title(title)
    plt.grid(True)
    plt.show()

# For 1-minute signal (better frequency resolution)
plot_power_spectrum(x_1min, fs, title='Power spectrum (1 minute)')