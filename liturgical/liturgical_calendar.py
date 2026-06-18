from datetime import timedelta, date
from .computus import calcular_pascua
from liturgical.major_feasts import get_major_feasts


class LiturgicalCalendar:

    def __init__(self, year: int):
        self.year = year
        self.calendar = {}
        self._build()

    # =====================================================
    # CONSTRUCCIÓN DEL AÑO LITÚRGICO
    # =====================================================

    def _build(self):

        pascua = calcular_pascua(self.year)

        # =========================
        # EPIFANÍA
        # =========================
        epifania = date(self.year, 1, 6)
        self.calendar[epifania] = "Epifanía"

        septuagesima = pascua - timedelta(days=63)

        # Primer domingo después de Epifanía
        dias_hasta_domingo = (6 - epifania.weekday()) % 7
        primer_domingo_epifania = epifania + timedelta(days=dias_hasta_domingo)

        domingos_epifania = []
        current = primer_domingo_epifania

        while current < septuagesima:
            domingos_epifania.append(current)
            current += timedelta(days=7)

        for i, fecha in enumerate(domingos_epifania):
            if i == len(domingos_epifania) - 1:
                self.calendar[fecha] = "Transfiguración"
            else:
                self.calendar[fecha] = f"{i+1}º Domingo después de Epifanía"

        # =========================
        # PRE-CUARESMA
        # =========================
        self.calendar[septuagesima] = "Septuagésima"
        self.calendar[pascua - timedelta(days=56)] = "Sexagésima"
        self.calendar[pascua - timedelta(days=49)] = "Quincuagésima"

        # =========================
        # CUARESMA
        # =========================
        cuaresma_nombres = [
            "Invocabit",
            "Reminiscere",
            "Oculi",
            "Laetare",
            "Judica",
            "Palmarum"
        ]

        primer_domingo_cuaresma = pascua - timedelta(days=42)

        for i, nombre in enumerate(cuaresma_nombres):
            fecha = primer_domingo_cuaresma + timedelta(days=7*i)
            self.calendar[fecha] = nombre

        # =========================
        # TIEMPO DE PASCUA
        # =========================
        pascua_nombres = [
            "Resurrección",
            "Quasimodogeniti",
            "Misericordias Domini",
            "Jubilate",
            "Cantate",
            "Rogate",
            "Exaudi"
        ]

        for i, nombre in enumerate(pascua_nombres):
            fecha = pascua + timedelta(days=7*i)
            self.calendar[fecha] = nombre

        # =========================
        # TRINIDAD
        # =========================
        trinidad = pascua + timedelta(days=56)
        self.calendar[trinidad] = "Santísima Trinidad"

        # =========================
        # DOMINGOS DESPUÉS DE TRINIDAD
        # =========================
        inicio_adviento = self._calcular_adviento()

        current = trinidad + timedelta(days=7)
        contador = 1

        while current < inicio_adviento:
            nombre = f"{contador}º Domingo después de Trinidad"
            self.calendar[current] = nombre
            contador += 1
            current += timedelta(days=7)

        # =========================
        # ADVIENTO
        # =========================
        adviento_nombres = [
            "1º Domingo de Adviento",
            "2º Domingo de Adviento",
            "Gaudete",
            "4º Domingo de Adviento"
        ]

        for i, nombre in enumerate(adviento_nombres):
            fecha = inicio_adviento + timedelta(days=7*i)
            self.calendar[fecha] = nombre

        # =========================
        # AÑADIR FIESTAS MAYORES
        # =========================
        self._add_major_feasts(pascua)

    # =====================================================
    # FIESTAS MAYORES
    # =====================================================

    def _add_major_feasts(self, pascua):

        major_feasts = get_major_feasts(self.year, pascua)

        for fecha, nombre in major_feasts.items():

            # Regla simple de precedencia:
            # las fiestas mayores reemplazan domingos
            self.calendar[fecha] = nombre

    # =====================================================
    # CÁLCULO DE ADVIENTO
    # =====================================================

    def _calcular_adviento(self) -> date:
        """
        Adviento comienza el domingo entre
        27 de noviembre y 3 de diciembre.
        """

        # Buscar domingo entre 27–30 noviembre
        for dia in range(27, 31):
            fecha = date(self.year, 11, dia)
            if fecha.weekday() == 6:
                return fecha

        # Buscar 1–3 diciembre
        for dia in range(1, 4):
            fecha = date(self.year, 12, dia)
            if fecha.weekday() == 6:
                return fecha

    # =====================================================
    # OUTPUT ORDENADO
    # =====================================================

    def get_calendar(self):
        return dict(sorted(self.calendar.items()))