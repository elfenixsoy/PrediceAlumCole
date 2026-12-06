# -*- coding: utf-8 -*-
"""Base de Datos Oficial ESCALE MINEDU (2015 - 2026) — Distrito de Nuñoa, Melgar, Puno."""

PERIODO_HISTORICO = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
PERIODO_PROYECTADO = [2027, 2028]

COLEGIOS = [
    {
        "id": "tupac-amaru",
        "nombre": "IE TUPAC AMARU",
        "nombre_corto": "Túpac Amaru",
        "codigo_ie": "24119327",
        "codigo_modular": "0239517",
        "codigo_local": "460313",
        "area": "Urbana",
        "direccion": "Avenida Washinton Guerra S/N",
        "centro_poblado": "NUÑOA",
        "director": "Flores Luna Percy",
        "genero_2026": {"H": 137, "M": 119},
        "historico": {
            "total":     [610, 562, 519, 485, 405, 368, 327, None, 251, 256, 266, 256],
            "g1":        [133, 117,  90,  81,  56,  50,  52, None,  49,  61,  60,  51],
            "g2":        [133, 122, 110,  87,  76,  56,  55, None,  51,  47,  53,  51],
            "g3":        [121, 121, 111, 112,  88,  74,  57, None,  48,  51,  53,  51],
            "g4":        [103, 108, 109,  99, 100,  90,  74, None,  51,  50,  55,  53],
            "g5":        [120,  94,  99, 106,  85,  98,  89, None,  52,  47,  45,  50],
            "docentes":  [ 43,  46,  46,  46,  46,  45,  45, None,  45,  39,  38,  41],
            "secciones": [ 23,  23,  23,  23,  24,  21,  21, None,  21,  19,  19,  19],
            "sec_grados_2026": "4-4-4-4-3",
        },
        "observaciones": (
            "La ficha oficial ESCALE omite registros para 2022. Redujo sus secciones de 24 (2019) a 19 (2024–2026) "
            "y docentes de 46 a 41, manteniendo una atención personalizada de 6.2 alumnos por docente."
        ),
    },
    {
        "id": "tecnico-industrial",
        "nombre": "IE TECNICO INDUSTRIAL NUÑOA",
        "nombre_corto": "Técnico Industrial",
        "codigo_ie": "26289319",
        "codigo_modular": "1025055",
        "codigo_local": "460327",
        "area": "Urbana",
        "direccion": "Jiron Industrial 148",
        "centro_poblado": "NUÑOA",
        "director": "Cornejo Pumacajia Jorge Johann",
        "genero_2026": {"H": 73, "M": 62},
        "historico": {
            "total":     [278, 234, 222, 209, 205, 201, 190, None, 179, 151, 141, 135],
            "g1":        [ 58,  50,  35,  36,  35,  42,  38, None,  37,  28,  27,  24],
            "g2":        [ 58,  53,  53,  38,  37,  33,  42, None,  31,  32,  23,  25],
            "g3":        [ 63,  46,  50,  56,  43,  41,  34, None,  39,  22,  32,  25],
            "g4":        [ 52,  45,  38,  44,  49,  35,  41, None,  38,  31,  27,  36],
            "g5":        [ 47,  40,  46,  35,  41,  50,  35, None,  34,  38,  32,  25],
            "docentes":  [ 20,  21,  21,  22,  21,  25,  25, None,  24,  23,  25,  24],
            "secciones": [ 10,  10,  10,  10,  10,  10,  10, None,  10,  10,  10,  10],
            "sec_grados_2026": "2-2-2-2-2",
        },
        "observaciones": (
            "Sin dato en 2022. Conserva 10 secciones fijas (2 por grado) y 24 docentes (por su especialidad técnica), "
            "generando una baja carga de 13.5 alumnos/sección y 5.6 alumnos/docente."
        ),
    },
    {
        "id": "domingo-savio",
        "nombre": "IE DOMINGO SAVIO",
        "nombre_corto": "Domingo Savio",
        "codigo_ie": "26289564",
        "codigo_modular": "1580182",
        "codigo_local": "793152",
        "area": "Urbana",
        "direccion": "Calle Huascar",
        "centro_poblado": "NUÑOA",
        "director": "Antezana Velasquez Juan",
        "genero_2026": {"H": 86, "M": 82},
        "historico": {
            "total":     [163, 197, 218, 205, 219, 218, 215, 200, 200, 185, 174, 168],
            "g1":        [ 34,  51,  60,  29,  46,  51,  32,  46,  43,  34,  29,  39],
            "g2":        [ 31,  44,  51,  61,  30,  45,  54,  33,  44,  42,  31,  29],
            "g3":        [ 27,  32,  43,  43,  60,  31,  45,  47,  29,  40,  42,  28],
            "g4":        [ 37,  31,  32,  42,  43,  56,  30,  44,  42,  27,  40,  37],
            "g5":        [ 34,  39,  32,  30,  40,  35,  54,  30,  42,  42,  32,  35],
            "docentes":  [ 15,  18,  19,  22,  20,  22,  22,  23,  22,  23,  25,  25],
            "secciones": [  9,   9,   9,  10,  20,  10,  10,  10,  10,  10,  10,  10],
            "sec_grados_2026": "2-2-2-2-2",
        },
        "observaciones": (
            "Incrementó su plana docente de 15 (2015) a 25 (2025–2026) mientras estabilizó 10 secciones (2 por grado). "
            "El registro de 20 secciones en 2019 es una anomalía censal puntual."
        ),
    },
    {
        "id": "pasanacollo",
        "nombre": "IE PASANACOLLO",
        "nombre_corto": "Pasanacollo",
        "codigo_ie": "24091007",
        "codigo_modular": "1580646",
        "codigo_local": "793642",
        "area": "Rural",
        "direccion": "Pasanacollo",
        "centro_poblado": "PASANACOLLO",
        "director": "Arenas Mullisaca Pascual Gumercindo",
        "genero_2026": {"H": 27, "M": 27},
        "historico": {
            "total":     [74, 80, 81, 68, 72, 65, 67, 60, 66, 57, 57, 54],
            "g1":        [14, 16, 15, 11, 15, 11, 14,  9, 19, 11, 10,  7],
            "g2":        [22, 15, 16, 15, 11, 14, 12, 13, 11, 16, 10, 10],
            "g3":        [19, 20, 18, 14, 16, 12, 14, 12, 11, 11, 16, 10],
            "g4":        [11, 19, 16, 15, 14, 15, 12, 14, 11, 10, 11, 16],
            "g5":        [ 8, 10, 16, 13, 16, 13, 15, 12, 14,  9, 10, 11],
            "docentes":  [ 8,  7,  8,  8,  7,  8,  8,  8,  8,  9,  7,  8],
            "secciones": [ 5,  5,  5,  5,  5,  5,  5,  5, 15,  5,  5,  5],
            "sec_grados_2026": "1-1-1-1-1",
        },
        "observaciones": (
            "Opera en ámbito rural con 1 sección única por grado (5 secciones) y 8 docentes estables, "
            "garantizando continuidad educativa con aulas de 7 a 16 estudiantes."
        ),
    },
]
