"""Read symbols in the scope of the dated equation, before any line is moved.

The input coordinates belong to 7deebfc. Substitution is simultaneous. In
particular a role added to a symbol must never be read again as a new token.
"""

import re


def apply(s, pairs):
    # Leave control sequences and letters in typeface instructions intact.
    # Longer explicitly listed constructs precede the generic TeX alternatives.
    cases = sorted(pairs, key=len, reverse=True)
    literal = "|".join(
        re.escape(x) + (r"(?![a-zA-Z])" if re.fullmatch(r"\\[A-Za-z]+", x) else "")
        for x in cases
    )
    protect = r"\\(?:mathrm|mathcal|mathbb|mathfrak|mathsf|mathbf|text|begin|end|operatorname)\s*(?:\{[^{}]*\}|[A-Za-z])|\\rm\s+[A-Za-z]+|\\[A-Za-z]+"
    return re.sub(literal + "|" + protect, lambda m: pairs.get(m[0], m[0]), s)


def context(n, s):
    # The real unit octonions here already use the context multiplication.
    p = {
        r"\mathsf{Sing}": r"B_{\rm spin}",
        r"\Sigma": r"\Sigma_{\rm spin}",
        r"\hat N": r"\widehat N_{\rm count}",
        r"\Phi": r"\Phi_{\rm state}",
        r"F_{\mu\nu}": r"F_{{\rm free},\mu\nu}",
        r"F^{\mu\nu}": r"F_{\rm free}^{\mu\nu}",
    }
    if n in (205, 219, 220, 755):
        p[r"\sum_p"] = r"\sum_{p=0}^{3}"
    if n in (755, 756):
        for slot in ["0", "p", "j"]:
            p[r"\xi_" + slot] = r"\xi^{\rm LL}_" + slot + r"(\mathbf x)"
    if n == 704:
        p[r"\sigma_3"] = r"\tau_3"
    if n in (960, 961, 982):
        p[r"\chi"] = r"\psi_{\rm test}"
    if n in (1227, 1228):
        p[r"\psi_{\rm L}"] = r"\chi_{\rm Weyl,left}"
        p[r"\psi_{\rm R}"] = r"\phi_{\rm Weyl,right}"
    if 1277 <= n <= 1302:
        p[r"\hat\phi"] = r"\widehat\phi_{\rm real}"
        p[r"\hat\Pi"] = r"\widehat\Pi_{\rm real}"
    if 1303 <= n <= 1311:
        p[r"\hat\phi"] = r"\widehat\phi_{\rm complex}"
    if n == 1309:
        p[r"\hat Q"] = r"\widehat Q_{\rm scalar}"
    if n == 1332:
        p[r"F^{0j}"] = r"F_{\rm free}^{0j}"
    if n in (927, 928):
        p[r"\chi"] = r"\phi_{\rm Weyl,right}"
    if n == 929:
        p[r"\chi"] = r"\chi_{\rm Weyl,left}"
    if n == 62:
        p["c"] = r"c_{\rm light}"
    if 575 <= n <= 584:
        p["c"] = r"c_{\rm twist}"
    if 1245 <= n <= 1265 or n == 1594:
        p.update(
            {
                r"\hat\Psi": r"\widehat\Psi_{\rm free}",
                r"\hat\Psi_a": r"\widehat\Psi_{{\rm free},a}",
                r"\hat\Psi_b": r"\widehat\Psi_{{\rm free},b}",
                r"\sigma_0": "1_2",
                r"\sigma": r"\tau",
                r"\mathsf E_{\rm LL}": r"{E_{\rm internal}}",
            }
        )
    if n == 1261:
        p[r"\sigma_0"] = "1_2"
    if n == 106:
        p[r"\mathsf{Sing}"] = r"B_{\rm spin}"
    return apply(s, p)


def earlier(n, s):
    # Frame labels alpha and beta of the six-generator model refer to its
    # selected four-space. A hat records that role even in a primed summation.
    p = {
        r"\gamma^5": r"J_{\rm circle}",
        r"\Gamma": r"\Gamma_{\rm split}",
        r"\varGamma": r"{\Gamma_{\rm coordinate}}",
        r"\Upsilon_{\rm R2}": r"\Upsilon_{\rm split}",
        r"\Phi_0": r"\Phi_{{\rm prescribed},0}",
        r"\Phi": r"\Phi_{\rm prescribed}",
        r"\psi'": r"\psi_{{\rm split},2}",
        r"\psi": r"\psi_{{\rm split},1}",
        r"\mathbf k_\psi": r"\mathbf k_{\rm split}",
        r"\mathbf k_\Phi": r"\mathbf k_{\rm prescribed}",
        r"\Lambda": r"\Lambda_{\rm volume}",
        r"\mathsf{chem}": r"\mu_{{\rm chemical},28}",
        r"\mathcal G_\mu": r"\Gamma_{{\rm spin},28,\mu}",
        r"\mathsf{Sing}": r"B_{\rm spin}",
        r"\mathsf{Pair}_{ab}": r"\widehat P_{28,ab}",
        r"\mathsf{Pair}": r"\widehat P_{28}",
        r"\mathsf{gp}": r"G_{28,\rm contact}",
        r"\mathsf{Dark}_\mu": r"A_{28,\rm hidden,\mu}",
        r"\mathsf{Dark}": r"A_{28,\rm hidden}",
        r"\mathsf{Wg}^j": r"\mathsf{Wg}^{\iota}",
        r"\Psi_a": r"\widehat\Psi_{28,a}",
        r"\Psi_b": r"\widehat\Psi_{28,b}",
        r"\bar\Psi_a": r"\overline{\widehat\Psi}_{28,a}",
        r"\bar\Psi_b": r"\overline{\widehat\Psi}_{28,b}",
        r"m_{\rm B}": r"m_{\rm compensator}",
        "G_N": r"G_{\rm Newton}",
        r"\mathcal C": r"C_{\rm split}",
        r"\theta'": r"\theta_{\rm orientation}",
    }
    if 388 <= n <= 1215 or 1411 <= n <= 1582 or 1800 <= n <= 1856:
        p.update(
            {
                r"^\alpha": r"^{\hat\alpha}",
                r"^\beta": r"^{\hat\beta}",
                r"_\alpha": r"_{\hat\alpha}",
                r"_\beta": r"_{\hat\beta}",
                r"\alpha": r"\hat\alpha",
                r"\beta": r"\hat\beta",
                r"\sum_\alpha": r"\sum_{\hat\alpha}",
                r"\gamma": r"\gamma_{\rm split}",
                "S": r"S_{\rm split}",
                "S_0": r"S_{{\rm split},0}",
                "S_8": r"S_{{\rm split},8}",
                "U": r"U_{\rm compact}",
                "X_8": r"X_{{\rm split},8}",
                "G": r"G_{\rm induced}",
                r"G_{\mu\nu}": r"G_{{\rm induced},\mu\nu}",
                r"G_{\rho\lambda}": r"G_{{\rm induced},\rho\lambda}",
                r"G_{\lambda\nu}": r"G_{{\rm induced},\lambda\nu}",
                r"G_{\lambda\mu}": r"G_{{\rm induced},\lambda\mu}",
                r"g_{AB}": r"g_{{\rm auxiliary},AB}",
                r"g^{AB}": r"g_{\rm auxiliary}^{AB}",
                r"g_{AA}": r"g_{{\rm auxiliary},AA}",
                r"g_{BB}": r"g_{{\rm auxiliary},BB}",
                r"g_{hh}": r"g_{{\rm auxiliary},hh}",
                r"g_{\alpha\beta}": r"g_{{\rm frame},\hat\alpha\hat\beta}",
                r"\theta": r"\theta_{\rm rolling}"
                if 1411 <= n <= 1450
                else r"\theta_{\rm spatial}"
                if 1064 <= n <= 1156
                else r"\theta_{\rm circle}",
                r"\Omega_\mu": r"\Omega_{{\rm split},\mu}",
                r"\Omega_\nu": r"\Omega_{{\rm split},\nu}",
                r"\Omega'_\mu": r"\Omega'_{{\rm split},\mu}",
                r"\Omega^5_\mu": r"\Omega_{{\rm circle},\mu}",
                r"F^h": r"F_{\rm compact}^{h}{}",
                r"F^{\mathfrak z}": r"F_{\rm circle}{}",
                r"F_": r"F_{\rm split}{}_",
                r"F[w]": r"F[w_{\rm Lorentz}]",
                r"w_": r"w_{\rm Lorentz}{}_",
                r"w^{(1)}": r"w_{\rm Lorentz}^{(1)}{}",
            }
        )
        for indices in [
            r"\alpha\alpha",
            r"\alpha\beta",
            r"\alpha'\alpha'",
            r"\beta\beta",
        ]:
            p["g^{" + indices + "}"] = (
                r"g_{\rm frame}^{"
                + indices.replace(r"\alpha", r"\hat\alpha").replace(
                    r"\beta", r"\hat\beta"
                )
                + "}"
            )
        if 440 <= n <= 458 or 504 <= n <= 525:
            p["X"] = r"X_{\rm split}"
        if n in (854, 1824):
            p["X_8"] = r"X_{{\rm split},8}"
        if n == 854:
            p.update(
                {
                    "X": r"X_{\rm split}",
                    "Y": r"Y_{\rm split}",
                    "Y_8": r"Y_{{\rm split},8}",
                }
            )
        if n in (439, 444) and s == "g":
            return r"g_{\rm auxiliary}"
        if n == 770 and s == "-g":
            return r"-g_{\rm frame}"
        if n == 849 and s == "g":
            return r"g_{\rm frame}"
        p[r"g_{\alpha\alpha}"] = r"g_{{\rm frame},\hat\alpha\hat\alpha}"
        if s == "w":
            p["w"] = r"w_{\rm Lorentz}"
        if n == 1838:
            p[r"\mathcal A"] = r"q_{\rm circle}"
        if n in range(777, 817):
            p[r"\mathcal A"] = r"q_{\rm circle}"
        p[r"^{(w)}"] = r"^{(w_{\rm Lorentz})}"
    if 1216 <= n <= 1410 or 1465 <= n <= 1582 or n >= 1857:
        p.update({"m": r"m_{28,\rm fermion}", "U": r"U_{28,\rm hidden}"})
        if n in (1254, 1300, 1318, 1387, 1398, 1399):
            p[r"\sigma"] = r"\tau"
            if n == 1254:
                p["j"] = r"{\iota}"
            if n == 1300:
                p["h"] = r"{\iota}"
        if n == 1398:
            p["X"] = r"X_{28,\rm hidden}"
        if n in (1254, 1264, 1278, 1286):
            p[r"D_\mu"] = r"D_{28,\mu}"
    return apply(s, p)


def later(n, s):
    """Keep Dirac, hidden, gravitational and Standard Model factors distinct."""
    p = {
        r"\Upsilon_{\rm ds}": r"\widehat\Psi_{30}",
        r"\psi": r"\widehat\Psi_{30}",
        r"\bar\psi": r"\overline{\widehat\Psi}_{30}",
        r"\bar\Upsilon_{\rm ds}": r"\overline{\widehat\Psi}_{30}",
        r"\psi_{\mathrm u}": r"\widehat\Psi_{30,\mathrm u}",
        r"\psi_{\mathrm d}": r"\widehat\Psi_{30,\mathrm d}",
        r"\chi": r"\widehat\Psi_{30,\rm rotated}",
        r"\bar\chi": r"\overline{\widehat\Psi}_{30,\rm rotated}",
        r"\gamma_5": r"\gamma^{\rm ch}_{\rm LL}",
        r"\gamma_\mu": r"\gamma_{{\rm LL},\mu}",
        r"\gamma_\nu": r"\gamma_{{\rm LL},\nu}",
        r"\gamma": r"\gamma_{\rm LL}",
        r"\gamma^{ab}": r"\gamma_{\rm LL}^{\hat a\hat b}",
        r"\gamma^a": r"\gamma_{\rm LL}^{\hat a}",
        r"\gamma_b": r"\gamma_{{\rm LL},\hat b}",
        r"\gamma^e": r"\gamma_{\rm LL}^{\hat e}",
        r"\Sigma_\mu": r"\Gamma_{{\rm spin},30,\mu}",
        r"\mathbb S": r"S_{\rm basis}",
        r"\omega_{\mu ab}": r"\omega_{\mu\hat a\hat b}",
        r"e_a": r"e_{\hat a}",
        r"e^{a\nu}": r"e^{\hat a\nu}",
        r"\Gamma_{\rm CJT}": r"\Gamma_{\rm functional}",
        r"\rho_\Lambda": r"\rho_{\rm target}",
        r"\rho_{\rm vac}": r"\rho_{\rm energy}",
        r"\Lambda_*": r"\Lambda_{\rm match}",
        r"^\Lambda": r"^{\Lambda_{\rm cutoff}}",
        r"\Lambda": r"\Lambda_{\rm cutoff}",
        r"G_D": r"G_{30,\rm pair}",
        r"G_Z": r"G_{30,\rm exchange}",
        r"G_S": r"G_{30,\rm scalar}",
        r"G_P": r"G_{30,\rm pseudoscalar}",
        r"G_A": r"G_{30,\rm current}",
        r"G_c": r"G_{30,\rm critical}",
        r"g_N": r"g_{\rm N}",
        r"T_a": r"T_{{\rm hidden},\iota}",
        r"T_3": r"T_{{\rm hidden},3}",
        r"T_2": r"T_{{\rm hidden},2}",
        r"T_1": r"T_{{\rm hidden},1}",
        r"X_A": r"X_{{\rm generator},A}",
        r"N": r"N_{\rm hidden}",
        r"N_B": "N_B",
        r"N_F": "N_F",
        r"D_\mu": r"D_{30,\mu}",
        r"\mathcal D_\mu": r"\mathcal D_{30,\mu}",
        r"\mathbb A_\mu": r"K_{30,\mu}",
        r"\mathcal A": r"\mathcal A",
        r"\Phi": r"\Phi_{30,\rm polar}"
        if n in (192, 194, 205)
        else r"\Phi_{30,\rm channels}",
        "M_0": r"M_{{\rm background},0}",
        "M": r"M_{\rm background}",
        r"M_{\rm b}": r"M_{\rm ball}",
        "m_B": r"m_{\rm number\,vector}",
        "m_D": r"m_{\rm screening}",
        r"\mathcal C": r"\mathcal C",
        r"C": r"C_{\rm LL}",
        r"V_{\rm ds}": r"V_{30}",
        r"\lambda": r"\lambda_{\rm density}",
        r"\mathrm{cg}": r"G_{30,\rm compact}",
        r"\mathrm{ncg}": r"{G_{30,\rm noncompact}}",
    }
    if n == 130:
        for channel in ("P", "S"):
            p[r"\Phi^a_{\rm " + channel + "}"] = (
                r"\Phi_{30,\rm channels," + channel + r"}^{\iota}"
            )
    if n in (40, 41, 42, 404):
        p["e_"] = "f_"
        p["e_a"] = "f_a"
        if s == "e_a^2=-1":
            return r"f_a^2=-1\ (1\le a\le7)"
    if n in (50, 51, 52, 53, 54, 56, 57, 335, 380, 404):
        p.update(
            {
                "S": r"S_{\rm lift}",
                "X": r"X_{\rm event}",
                r"\chi": r"\chi_{\rm Weyl,left}",
                r"\phi": r"\phi_{\rm Weyl,right}",
            }
        )
        if n in (53, 54, 404):
            p[r"\eta"] = r"\vartheta"
    if n in (253, 255):
        p[r"\partial_a"] = r"\partial_{\hat a}"
    if n == 337:
        p["S"] = r"S_{\rm basis}"
    if n in (76, 92, 382):
        p["G"] = r"G_{\rm group}"
    if n in (81, 94, 95, 107, 115, 119, 120, 124, 130, 135, 192, 383, 384, 388):
        p.update(
            {
                r"\sigma": r"\tau",
                r"^a": r"^{\iota}",
                r"_a": r"_{\iota}",
                r"^{a\mu\nu}": r"^{\iota\mu\nu}",
                r"^{a\dagger}": r"^{\iota\dagger}",
                r"\tau_a": r"\tau_\iota",
                r"\sigma_a": r"\tau_\iota",
            }
        )
    if n in (38, 58, 59, 381):
        p[r"\sigma_a"] = r"\sigma_j"
    if (
        n in (85, 86, 87, 160, 164, 230, 383)
        and s == "D"
        or n == 86
        and s.startswith("D=")
    ):
        p["D"] = r"D_{\rm dilation}"
    if n == 164:
        p["_D"] = r"_{D_{\rm dilation}}"
    if n == 87:
        p[r"a^\mu"] = r"\mathsf a^\mu"
    if n in (96, 97):
        p["g"] = r"g_{\rm change}"
    if n in (99, 398):
        p.update(
            {
                "f": r"f_{\rm SM}",
                "Y": r"Y_{\rm hypercharge}",
                r"D_\mu": r"D_{{\rm SM},\mu}",
                "G^A": r"G_{\rm SM}^A{}",
                "W'^a": r"W_{\rm SM}^a{}",
                "B'": r"B_{\rm SM}{}",
                "t^A": r"t_{\rm color}^A",
                r"\tau^a": r"\tau_{\rm weak}^a",
            }
        )
    if n in (68, 107, 112, 130, 137, 156, 158, 386):
        p["m"] = r"m_{30,\rm bare}"
    if n == 135:
        p["M"] = r"M_{\rm pair\,basis}"
    if n == 139:
        p["q"] = r"q_{\rm source}"
    if n in (139, 180, 395):
        p["r"] = r"r_{\rm separation}"
    if n == 180:
        p.update({"q_1": r"q_{{\rm hidden},1}", "q_2": r"q_{{\rm hidden},2}"})
    if n in (181, 182):
        for j in "123":
            p["t_" + j] = r"T_{{\rm hidden}," + j + "}"
    if n == 139:
        p["g"] = r"g_{\rm source}"
    if n == 138:
        p[r"\vartheta"] = r"\vartheta_{\rm mass}"
    if n == 144:
        p.update({"G": r"G_{\rm auxiliary}", "s": r"s_{\rm auxiliary}"})
    if n in (137, 145, 150, 157, 389):
        p[r"\sigma"] = r"\sigma_{\rm mean}"
        p[r"\pi"] = r"\pi_{\rm mean,3}"
        p[r"\pi^2}\int"] = r"\pi^2}\int"
    if n == 156:
        p[r"\pi_0"] = r"\pi_{{\rm mean},3,0}"
    if n in (190, 191, 198, 202, 214, 390):
        p[r"\mu"] = r"\mu_{\rm chemical}"
    if n in (193, 202, 203, 205, 206, 207, 208, 235, 387):
        p["G"] = r"G_{30,\rm total}"
    if n in (205, 206, 207, 208, 391):
        p["F"] = r"F_{\rm anomalous}"
    if n in (254, 255, 399):
        p.update(
            {
                "g": r"g_{\rm Lord}",
                r"a_{ab}{}^e": r"a_{{\rm Lord},\hat a\hat b}{}^{\hat e}",
                r"\mathcal C_{ba}{}^e": r"C_{\hat b\hat a}{}^{\hat e}",
            }
        )
    if n in (270, 274, 401):
        p["G"] = r"G_{\rm Newton}"
    if n in (274, 275, 402):
        p["m"] = r"m_{\rm pair}"
    if n in (288, 289, 290, 293, 403):
        p.update(
            {
                "c": r"c_{\rm vacuum}",
                r"c_{\rm all}": r"c_{\rm vacuum,all}",
                r"c_{\rm dark}": r"c_{\rm vacuum,dark}",
                r"V_{\min}": r"V_{\min}/\Lambda_{\rm cutoff}^4",
            }
        )
    if n in (301, 400):
        p["a"] = r"a_{\rm scale}"
    if n == 279:
        return r"T_{\mu\nu}=\rho_{\rm energy}g_{\mu\nu}"
    return apply(s, p)


def rewrite(key, n, s):
    return {"Context": context, "28": earlier, "30": later}[key](n, s)
