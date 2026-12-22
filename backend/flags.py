"""Flags de los retos web.

Este repositorio es publico, asi que las flags no pueden estar escritas aqui.
Se calculan a partir de la variable de entorno CTF_FLAG_SECRET, que solo
existe en el servidor: bxf{<nombre>_<12 primeros hex de HMAC-SHA256(secreto, id)>}

Sin esa variable se sirven las flags antiguas, para que un despliegue a medias
no rompa los retos. La base de datos solo guarda el SHA-256 de cada flag.
"""
import hashlib
import hmac
import os

# id: (nombre de la flag nueva, flag antigua, ya publica)
_RETOS = {
    "W01": ("puerta_sin_cartel", "bxf{fuzz1ng_1s_k3y_t0_d1sc0v3ry}"),
    "W02": ("numero_ajeno", "bxf{1d0r_m4st3r_4dm1n}"),
    "W03": ("navegador_de_casa", "bxf{sp00f1ng_h34d3rs_1s_34sy}"),
    "W04": ("siempre_verdadero", "bxf{sql1_byp4ss_m0ck3d_succ3ss}"),
    "W05": ("arbol_arriba", "bxf{p4th_tr4v3rs4l_3mul4t3d}"),
    "W06": ("mas_que_un_ping", "bxf{c0mm4nd_1nj3ct10n_s4f3ly_m0ck3d}"),
    "W07": ("secreto_corto", "bxf{w34k_jwt_s3cr3t_cr4ck3d}"),
    "W08": ("metodo_equivocado", "bxf{1nf0_d1scl0sur3_1n_3rr0rs}"),
    "W09": ("distinto_de_nada", "bxf{n0sql_j50n_byp4ss}"),
    "W10": ("el_recadero", "bxf{ssrf_1nt3rn4l_r3c0n_succ3ss}"),
    "W11": ("cien_seguidas", "bxf{m4th_4p1_scr1pt_m4st3r}"),
    "W12": ("no_mires_aqui", "bxf{r0b0ts_4re_n0t_h3lpful}"),
    "W13": ("confianza_ciega", "bxf{h34d3rs_can_b3_trust3d?}"),
    "W14": ("fila_de_mas", "bxf{un10n_bas3d_leak}"),
    "W15": ("galleta_del_jefe", "bxf{c00k13_m0nster_appr0ves}"),
    "W16": ("firma_opcional", "bxf{jwt_n0ne_is_danger0us}"),
    "W17": ("filtro_con_agujeros", "bxf{rce_w1thout_spac3s}"),
    "W18": ("metadatos_de_la_nube", "bxf{metadata_imds_v1_leak}"),
}


def flag(reto: str) -> str:
    nombre, antigua = _RETOS[reto]
    secreto = os.getenv("CTF_FLAG_SECRET", "").strip()
    if not secreto:
        return antigua
    firma = hmac.new(secreto.encode(), reto.encode(), hashlib.sha256).hexdigest()
    return "bxf{%s_%s}" % (nombre, firma[:12])
