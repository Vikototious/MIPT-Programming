import numpy as np
from scipy.optimize import curve_fit
from scipy.signal import lombscargle
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


def _damped_cos(dt, A, beta, omega, phi, y0):
    return A * np.exp(-beta * dt) * np.cos(omega * dt + phi) + y0


def _pure_cos(dt, A, omega, phi, y0):
    return A * np.cos(omega * dt + phi) + y0


def _linear(x, k, b):
    return k * x + b


def _estimate_osc_p0(dt, y):
    """Автоматическая оценка начальных параметров (A, beta, omega, phi, y0)."""
    y0 = float(np.mean(y))
    yc = y - y0
    span = float(dt[-1] - dt[0])
    step_med = float(np.median(np.diff(dt)))

    w_min = max(2 * np.pi / (2.0 * span), 1e-3)
    w_max = np.pi / step_med * 0.95
    w_grid = np.linspace(w_min, w_max, 4000)
    pgram = lombscargle(dt, yc, w_grid, precenter=True)
    omega0 = float(w_grid[np.argmax(pgram)])

    M = np.column_stack([np.cos(omega0 * dt), np.sin(omega0 * dt)])
    c1, c2 = np.linalg.lstsq(M, yc, rcond=None)[0]
    A0 = float(np.hypot(c1, c2))
    phi0 = float(np.arctan2(-c2, c1))
    return A0, 0.0, omega0, phi0, y0


def print_oscillation_report(res, title="", unit="°"):
    """Вывод амплитуды, периода и параметров затухания в консоль."""
    u_sep = "" if unit == "°" else " "
    header = f"=== Результаты аппроксимации{f': {title}' if title else ''} ==="
    print(header)
    if "k" in res:
        print(f"Наклон k         = ({res['k']:.4g} ± {res['s_k']:.2g})")
        print(f"Сдвиг b          = ({res['b']:.4g} ± {res['s_b']:.2g})")
        print(f"RMSE             = {res['rmse']:.4g}")
        return

    t0_note = f" (при t0 = {res['t0']:.3f} с)" if abs(res.get("t0", 0.0)) > 1e-9 else ""
    print(f"Амплитуда A0     = ({res['A']:.3f} ± {res['s_A']:.3f}){u_sep}{unit}{t0_note}")
    print(f"Равновесие y0    = ({res['y0']:.3f} ± {res['s_y0']:.3f}){u_sep}{unit}")
    print(f"Период T         = ({res['T']:.4f} ± {res['s_T']:.4f}) с")
    print(f"Частота ω        = ({res['omega']:.5f} ± {res['s_omega']:.5f}) рад/с")
    print(f"RMSE остатков    = {res['rmse']:.3f}{u_sep}{unit}")

    if "beta" in res:
        print("--- Параметры затухания ---")
        print(f"Коэф. затух. β   = ({res['beta']:.5f} ± {res['s_beta']:.5f}) с⁻¹")
        if res["damping_resolved"]:
            print(f"Время релакс. τ  = ({res['tau']:.2f} ± {res['s_tau']:.2f}) с")
            print(f"Декремент λ      = ({res['lam']:.4f} ± {res['s_lam']:.4f})")
            print(f"Добротность Q    = ({res['Q']:.1f} ± {res['s_Q']:.1f})")
            print(f"Собств. ω0       = ({res['omega0']:.5f} ± {res['s_omega0']:.5f}) рад/с")
        else:
            print(
                f"Затухание статистически не выделяется на фоне шума "
                f"(β ≤ {res['damping_sigma_threshold']:.0f}σ_β)."
            )
            print(
                f"Оценка границ: β < {res['beta_upper']:.4f} с⁻¹, "
                f"λ < {res['lam_upper']:.4f}, "
                f"τ > {res['tau_lower']:.1f} с, "
                f"Q > {res['Q_lower']:.1f}"
            )


def plot_lab_graph(
    x,
    y,
    xerr=None,
    yerr=None,
    title="",
    xlabel=r"$t$, с",
    ylabel=None,
    unit="°",
    data_label="Эксперимент",
    fit="damped",          # "damped", "harmonic", "linear" или None
    center_zero=True,      # True — вычесть положение равновесия y0 (для колебаний)
    show_envelope=True,    # True — показать огибающую ±A0*exp(-beta*t), если затухание достоверно
    damping_sigma=2.0,     # порог значимости затухания (beta > damping_sigma * s_beta)
    show_residuals=False,  # True — добавить нижний график остатков
    connect_points=False,  # True — соединить точки тонкой линией
    comma_decimal=True,    # True — десятичная запятая на осях и в легенде
    verbose=True,          # True — печатать сводку параметров в консоль
    save_path=None,        # например, "mass_B.pdf" или "mass_B.png"
    dpi=300,
    figsize=(7.8, 5.0),
    show=True,
):
    """
    Универсальный шаблон для построения графика y(x) с аппроксимацией,
    центрированием колебаний вокруг нуля и расчётом параметров затухания.
    Возвращает (fig, results_dict).
    """
    # 1. Приведение к массивам, фильтрация NaN/inf и сортировка по x
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    mask = np.isfinite(x) & np.isfinite(y)
    x, y = x[mask], y[mask]

    if xerr is not None:
        xerr = np.asarray(xerr, dtype=float)[mask] if np.ndim(xerr) > 0 else float(xerr)
    if yerr is not None:
        yerr = np.asarray(yerr, dtype=float)[mask] if np.ndim(yerr) > 0 else float(yerr)

    order = np.argsort(x)
    x, y = x[order], y[order]
    if np.ndim(xerr) > 0:
        xerr = xerr[order]
    if np.ndim(yerr) > 0:
        yerr = yerr[order]

    if ylabel is None:
        if fit != "linear" and center_zero:
            ylabel = rf"$\Delta\theta$, {unit}"
        else:
            ylabel = rf"$\theta$, {unit}"

    u_sep = "" if unit == "°" else " "

    # 2. Единый стиль оформления (подходит для вставки в LaTeX)
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelsize": 11,
        "axes.titlesize": 11,
        "legend.fontsize": 9,
        "xtick.direction": "in",
        "ytick.direction": "in",
    })

    if show_residuals and fit is not None:
        fig, (ax, ax_res) = plt.subplots(
            2, 1, figsize=(figsize[0], figsize[1] * 1.25),
            sharex=True, gridspec_kw={"height_ratios": [3, 1]}
        )
    else:
        fig, ax = plt.subplots(1, 1, figsize=figsize)
        ax_res = None

    # 3. Аппроксимация
    results = {}
    x_smooth = np.linspace(x[0], x[-1], 600)
    sigma_arg = yerr if (yerr is not None and np.ndim(yerr) > 0) else None
    y_fit_smooth = None
    env_smooth = None
    resid = None
    fit_label = None

    if fit in ("damped", "harmonic", "linear"):
        if fit == "damped":
            # Сдвиг времени к x[0] обеспечивает численную устойчивость при t0 ≠ 0
            t0 = float(x[0])
            dt = x - t0
            dt_smooth = x_smooth - t0
            t_sym = "t" if abs(t0) < 1e-9 else "(t - t_0)"
            A0, beta0, omega0_init, phi0, y0_i = _estimate_osc_p0(dt, y)

            popt, pcov = curve_fit(
                _damped_cos, dt, y,
                p0=[A0, beta0, omega0_init, phi0, y0_i],
                bounds=([0, -np.inf, 0, -2 * np.pi, -np.inf],
                        [np.inf, np.inf, np.inf, 2 * np.pi, np.inf]),
                sigma=sigma_arg, absolute_sigma=(sigma_arg is not None),
                maxfev=20000,
            )
            perr = np.sqrt(np.diag(pcov))
            A, beta, omega, phi, y0 = popt
            sA, s_beta, s_omega, s_phi, s_y0 = perr

            T = 2 * np.pi / omega
            s_T = (2 * np.pi / omega**2) * s_omega
            y_fit_pts = _damped_cos(dt, *popt)
            y_fit_smooth = _damped_cos(dt_smooth, *popt)
            resid = y - y_fit_pts
            rmse = float(np.sqrt(np.mean(resid**2)))

            damping_resolved = bool(beta > 0 and beta > damping_sigma * s_beta)

            results = dict(
                A=A, s_A=sA, beta=beta, s_beta=s_beta,
                omega=omega, s_omega=s_omega, T=T, s_T=s_T,
                phi=phi, s_phi=s_phi, y0=y0, s_y0=s_y0,
                t0=t0, rmse=rmse,
                damping_resolved=damping_resolved,
                damping_sigma_threshold=damping_sigma,
            )

            tail = "" if center_zero else " + y_0"
            formula = rf"$A_0 e^{{-\beta {t_sym}}}\cos(\omega {t_sym} + \varphi){tail}$"

            if damping_resolved:
                tau = 1.0 / beta
                s_tau = s_beta / (beta**2)

                lam = 2 * np.pi * beta / omega
                g_lam = np.array([0.0, 2 * np.pi / omega, -2 * np.pi * beta / omega**2, 0.0, 0.0])
                s_lam = float(np.sqrt(g_lam @ pcov @ g_lam))

                omega0 = float(np.hypot(omega, beta))
                g_w0 = np.array([0.0, beta / omega0, omega / omega0, 0.0, 0.0])
                s_w0 = float(np.sqrt(g_w0 @ pcov @ g_w0))

                Q = omega0 / (2.0 * beta)
                g_Q = np.array([
                    0.0,
                    -(omega**2) / (2.0 * beta**2 * omega0),
                    omega / (2.0 * beta * omega0),
                    0.0, 0.0,
                ])
                s_Q = float(np.sqrt(g_Q @ pcov @ g_Q))

                results.update(
                    tau=tau, s_tau=s_tau,
                    lam=lam, s_lam=s_lam,
                    Q=Q, s_Q=s_Q,
                    omega0=omega0, s_omega0=s_w0,
                )
                env_smooth = A * np.exp(-beta * dt_smooth)

                fit_label = (
                    f"МНК: {formula}\n"
                    f"$A_0 = ({A:.2f} \\pm {sA:.2f})${u_sep}{unit},  "
                    f"$T = ({T:.3f} \\pm {s_T:.3f})$ с\n"
                    f"$\\beta = ({beta:.4f} \\pm {s_beta:.4f})$ с$^{{-1}}$,  "
                    f"$\\lambda = ({lam:.3f} \\pm {s_lam:.3f})$,  "
                    f"$Q = ({Q:.1f} \\pm {s_Q:.1f})$"
                )
            else:
                beta_upper = max(beta, 0.0) + damping_sigma * s_beta
                lam_upper = beta_upper * T
                tau_lower = 1.0 / beta_upper
                Q_lower = np.pi / lam_upper
                results.update(
                    beta_upper=beta_upper,
                    lam_upper=lam_upper,
                    tau_lower=tau_lower,
                    Q_lower=Q_lower,
                )
                fit_label = (
                    f"МНК: {formula}\n"
                    f"$A_0 = ({A:.2f} \\pm {sA:.2f})${u_sep}{unit},  "
                    f"$T = ({T:.3f} \\pm {s_T:.3f})$ с\n"
                    f"$\\beta$ в пределах шума ($< {beta_upper:.3f}$ с$^{{-1}}$)"
                )

        elif fit == "harmonic":
            t0 = float(x[0])
            dt = x - t0
            dt_smooth = x_smooth - t0
            t_sym = "t" if abs(t0) < 1e-9 else "(t - t_0)"
            A0, _, omega0_init, phi0, y0_i = _estimate_osc_p0(dt, y)

            popt, pcov = curve_fit(
                _pure_cos, dt, y,
                p0=[A0, omega0_init, phi0, y0_i],
                bounds=([0, 0, -2 * np.pi, -np.inf],
                        [np.inf, np.inf, 2 * np.pi, np.inf]),
                sigma=sigma_arg, absolute_sigma=(sigma_arg is not None),
                maxfev=20000,
            )
            perr = np.sqrt(np.diag(pcov))
            A, omega, phi, y0 = popt
            sA, s_omega, s_phi, s_y0 = perr

            T = 2 * np.pi / omega
            s_T = (2 * np.pi / omega**2) * s_omega
            y_fit_pts = _pure_cos(dt, *popt)
            y_fit_smooth = _pure_cos(dt_smooth, *popt)
            resid = y - y_fit_pts
            rmse = float(np.sqrt(np.mean(resid**2)))

            results = dict(
                A=A, s_A=sA, omega=omega, s_omega=s_omega,
                T=T, s_T=s_T, phi=phi, s_phi=s_phi,
                y0=y0, s_y0=s_y0, t0=t0, rmse=rmse,
            )
            tail = "" if center_zero else " + y_0"
            formula = rf"$A_0\cos(\omega {t_sym} + \varphi){tail}$"
            fit_label = (
                f"МНК: {formula}\n"
                f"$A_0 = ({A:.2f} \\pm {sA:.2f})${u_sep}{unit},  "
                f"$T = ({T:.3f} \\pm {s_T:.3f})$ с"
            )

        elif fit == "linear":
            popt, pcov = curve_fit(
                _linear, x, y,
                sigma=sigma_arg, absolute_sigma=(sigma_arg is not None),
            )
            perr = np.sqrt(np.diag(pcov))
            k, b = popt
            sk, sb = perr
            y_fit_pts = _linear(x, *popt)
            y_fit_smooth = _linear(x_smooth, *popt)
            resid = y - y_fit_pts
            rmse = float(np.sqrt(np.mean(resid**2)))

            results = dict(k=k, s_k=sk, b=b, s_b=sb, rmse=rmse)
            fit_label = (
                r"МНК: $y = kx + b$" + "\n"
                + f"$k = ({k:.4g} \\pm {sk:.2g})$,  $b = ({b:.4g} \\pm {sb:.2g})$"
            )

    # 4. Центрирование колебаний вокруг нуля (отсчёт от равновесия y0)
    y_plot = y.copy()
    if center_zero and fit != "linear":
        offset = results["y0"] if "y0" in results else float(np.mean(y))
        y_plot = y_plot - offset
        if y_fit_smooth is not None:
            y_fit_smooth = y_fit_smooth - offset
        ax.axhline(0, color="gray", lw=0.9, ls="--", zorder=1)

    # 5. Отрисовка аппроксимации, огибающей и остатков
    if y_fit_smooth is not None:
        if comma_decimal:
            fit_label = fit_label.replace(".", "{,}")
        ax.plot(x_smooth, y_fit_smooth, color="#1f77b4", lw=1.6, zorder=2, label=fit_label)

        if show_envelope and env_smooth is not None:
            base = 0.0 if center_zero else results["y0"]
            t_sym = "t" if abs(results.get("t0", 0.0)) < 1e-9 else "(t - t_0)"
            ax.plot(
                x_smooth, base + env_smooth, color="#1f77b4", lw=1.0, ls="--", alpha=0.6,
                label=rf"Огибающая $\pm A_0 e^{{-\beta {t_sym}}}$",
            )
            ax.plot(x_smooth, base - env_smooth, color="#1f77b4", lw=1.0, ls="--", alpha=0.6)

        if ax_res is not None:
            ax_res.axhline(0, color="black", lw=0.8, ls="--")
            ax_res.plot(x, resid, "o-", ms=3.5, lw=0.8, color="#2ca02c")
            ax_res.set_ylabel("Остаток")
            ax_res.grid(True, linestyle=":", alpha=0.6)

    # 6. Отрисовка экспериментальных точек
    if connect_points:
        ax.plot(x, y_plot, "-", color="#d62728", lw=0.9, alpha=0.5, zorder=1)

    if xerr is not None or yerr is not None:
        ax.errorbar(
            x, y_plot, xerr=xerr, yerr=yerr, fmt="o", color="#d62728",
            ms=4.5, elinewidth=1.0, capsize=2.5, zorder=3, label=data_label,
        )
    else:
        ax.plot(x, y_plot, "o", color="#d62728", ms=4.5, zorder=3, label=data_label)

    # 7. Запас сверху под легенду, чтобы она не перекрывала пики
    if fit in ("damped", "harmonic"):
        y_min, y_max = float(np.min(y_plot)), float(np.max(y_plot))
        span = max(y_max - y_min, 1e-9)
        top_pad = 0.48 if (fit == "damped" and results.get("damping_resolved")) else 0.42
        ax.set_ylim(y_min - 0.10 * span, y_max + top_pad * span)
        legend_loc = "upper center"
    else:
        legend_loc = "best"

    if title:
        ax.set_title(title)
    ax.set_ylabel(ylabel)
    (ax_res if ax_res is not None else ax).set_xlabel(xlabel)
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend(loc=legend_loc, frameon=True, framealpha=0.95)

    # 8. Десятичные запятые на подписях осей
    if comma_decimal:
        fmt = FuncFormatter(lambda val, _: f"{val:g}".replace(".", ","))
        ax.xaxis.set_major_formatter(fmt)
        ax.yaxis.set_major_formatter(fmt)
        if ax_res is not None:
            ax_res.xaxis.set_major_formatter(fmt)
            ax_res.yaxis.set_major_formatter(fmt)

    fig.tight_layout()

    if verbose and results:
        print_oscillation_report(results, title=title, unit=unit)

    if save_path:
        fig.savefig(save_path, dpi=dpi, bbox_inches="tight")
    if show:
        plt.show()
    else:
        plt.close(fig)

    return fig, results


# ===================== ПРИМЕР ВЫЗОВА =====================
if __name__ == "__main__":
    t = np.array([
        0.0, 0.1667222, 0.3334556, 0.5001778, 0.6669111, 0.8336222,
        1.000356, 1.167078, 1.333811, 1.500533, 1.667256, 1.833978,
        2.0007, 2.167433, 2.334156, 2.500878, 2.6676, 2.834333,
        3.001056, 3.167778, 3.334511, 3.501233, 3.667956, 3.834678,
        4.0014, 4.168122, 4.334867, 4.501578, 4.6683, 4.835033,
        5.001756, 5.168478, 5.335211, 5.501933, 5.668656, 5.835389,
        6.0021, 6.168822, 6.335556, 6.502289, 6.669011, 6.835733,
        7.002456, 7.169178, 7.335911, 7.502633, 7.669356, 7.836078,
        8.002811, 8.169522, 8.336256, 8.502978, 8.669711, 8.836433,
        9.003156, 9.169878, 9.336611, 9.503333, 9.670056, 9.836778,
        10.0035, 10.17023, 10.33696, 10.50368, 10.67041, 10.83713,
        11.00386, 11.17058, 11.33731, 11.50402, 11.67077, 11.83748,
        12.0042, 12.1876, 12.35432, 12.52106, 12.68778, 12.8545,
        13.02123, 13.18796, 13.35468, 13.5214, 13.68812, 13.85484,
        14.02158, 14.1883, 14.35503, 14.52176, 14.68848, 14.8552,
        15.02193, 15.18866, 15.35538, 15.5221, 15.68882, 15.85554,
        16.02228, 16.189, 16.35573, 16.52246, 16.68918, 16.8559,
        17.02263, 17.18934, 17.35608, 17.5228, 17.68952, 17.85624,
        18.02298, 18.1897, 18.35643, 18.52316, 18.68988, 18.8566,
        19.02333, 19.19004,
    ])

    theta = np.array([
        -155.0561, -77.59258, -107.0764, -229.2795, -380.7541, -368.0544,
        -218.991, -115.1046, -99.92625, -176.8421, -304.9393, -369.9128,
        -282.0948, -165.4799, -112.5127, -140.2901, -228.8141, -329.5002,
        -321.736, -220.3836, -146.0989, -133.6553, -186.9112, -275.4691,
        -315.9878, -258.8112, -183.0822, -151.206, -171.573, -226.9749,
        -285.2551, -273.0448, -215.72, -173.9275, -171.9888, -202.2296,
        -253.8866, -266.855, -232.2243, -196.0664, -182.5638, -200.6661,
        -232.9175, -247.751, -230.5993, -204.404, -193.2665, -205.7256,
        -249.444, -242.1027, -223.3397, -201.8896, -196.4404, -210.3933,
        -228.1364, -241.6208, -227.454, -203.658, -194.6973, -208.0725,
        -230.4038, -239.7436, -225.0, -204.8424, -194.3936, -209.859,
        -228.6013, -239.1279, -224.1815, -204.1609, -195.0864, -209.2488,
        -231.009, -239.8757, -220.1696, -198.4349, -194.9951, -208.4822,
        -228.0128, -235.7625, -220.1696, -198.605, -193.4162, -206.0418,
        -230.9061, -237.7575, -222.3974, -197.418, -195.0304, -207.3499,
        -235.8044, -234.2239, -220.1696, -200.1062, -192.3554, -205.821,
        -230.2739, -236.3099, -220.4095, -195.2551, -190.3973, -211.9448,
        -229.5905, -232.8831, -211.5043, -194.0362, -194.1671, -210.6689,
        -231.6544, -233.7812, -210.5792, -194.0362, -195.0864, -214.177,
        -236.1429, -233.6156,
    ])

    fig, res = plot_lab_graph(
        t,
        theta,
        title="Колебания груза mass_B",
        fit="damped",
        center_zero=True,
        save_path="vpv/new.pdf",
    )