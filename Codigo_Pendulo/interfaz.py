import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt


def graficar_angulo(amp, d):
    fig, axs = plt.subplots(3, 2, figsize=(11, 8), sharex=True)
    paneles = [
        ("phi_deg", "θ (°)", None), ("omega_s", "ω (rad/s)", "omega"),
        ("alfa_s", "α (rad/s²)", "alfa"), ("Vt_s", "Vt (m/s)", "Vt"),
        ("At_s", "At (m/s²)", "At"), ("An_s", "An (m/s²)", "An"),
    ]
    for ax, (col, lab, col_excel) in zip(axs.T.ravel(), paneles):
        if col == "phi_deg":
            ax.plot(d["t"], d["phi_deg"], ".", ms=3, alpha=0.5, label="medido")
            ax.plot(d["t"], np.rad2deg(d["phi_s"]), lw=1.5, label="suavizado")
        else:
            if col_excel:
                ax.plot(d["t"], d[col_excel], ".", ms=3, alpha=0.3, label="Excel (sin suavizar)")
            ax.plot(d["t"], d[col], lw=1.5, label="suavizado")
        ax.set_ylabel(lab)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=7)
    axs[-1, 0].set_xlabel("Tiempo (s)")
    axs[-1, 1].set_xlabel("Tiempo (s)")
    fig.suptitle(f"Péndulo - amplitud {amp:g}°")
    fig.tight_layout()
    plt.show()


def graficar_todas_amplitudes(datos):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for amp, d in datos.items():
        ax.plot(d["t"], d["phi_deg"], ".", ms=3, alpha=0.4)
        ax.plot(d["t"], np.rad2deg(d["phi_s"]), lw=1.5, label=f"{amp:g}°")
    ax.set(xlabel="Tiempo (s)", ylabel="Ángulo respecto de la vertical (°)",
           title="Posición angular vs tiempo")
    ax.axhline(0, color="k", lw=0.5)
    ax.grid(alpha=0.3)
    ax.legend(title="Amplitud")
    fig.tight_layout()
    plt.show()


def graficar_periodo_vs_amplitud(resumen, T0):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.errorbar(resumen["amplitud medida (grados)"], resumen["T medido (s)"],
                yerr=resumen["desvio T (s)"].fillna(0), fmt="o", capsize=3, label="T medido")
    a = np.linspace(0, resumen["amplitud medida (grados)"].max() * 1.1, 100)
    ax.plot(a, T0 * (1 + np.deg2rad(a) ** 2 / 16), "--", label="T0·(1 + θ0²/16)")
    ax.axhline(T0, color="gray", lw=0.8, label="T0 (ángulo chico)")
    ax.set(xlabel="Amplitud (°)", ylabel="Período (s)", title="Período vs amplitud")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    plt.show()


def iniciar_interfaz(datos, resumen, T0):
    ventana = tk.Tk()
    ventana.title("Análisis del Péndulo")
    ventana.geometry("360x420")
    ventana.configure(padx=20, pady=20)

    tk.Label(ventana, text="Gráficas por ángulo", font=("Arial", 12, "bold")).pack(pady=(0, 10))

    # Crea un botón automáticamente por cada ángulo que exista en el Excel
    for amp, d in datos.items():
        btn = tk.Button(
            ventana,
            text=f"Ver análisis {amp:g}°",
            width=25,
            height=2,
            command=lambda a=amp, df=d: graficar_angulo(a, df)
        )
        btn.pack(pady=4)

    tk.Label(ventana, text="Gráficas generales", font=("Arial", 12, "bold")).pack(pady=(15, 10))

    tk.Button(
        ventana,
        text="Posición angular vs Tiempo (todas)",
        width=28,
        height=2,
        bg="#e1ecf4",
        command=lambda: graficar_todas_amplitudes(datos)
    ).pack(pady=4)

    tk.Button(
        ventana,
        text="Período vs Amplitud",
        width=28,
        height=2,
        bg="#e1ecf4",
        command=lambda: graficar_periodo_vs_amplitud(resumen, T0)
    ).pack(pady=4)

    ventana.mainloop()