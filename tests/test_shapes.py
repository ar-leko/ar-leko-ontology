"""Pruebas de las formas SHACL de datos de AR-LEKO.

El grafo de datos incluye la ontología para que skos:inScheme y las
subclases estén visibles. pySHACL se ejecuta sin inferencia OWL.
"""
from __future__ import annotations

import unittest
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
SHAPES_PATH = ROOT / "shapes" / "arleko-shapes.ttl"
ONTO_PATH = ROOT / "ontology" / "arleko-1.3.0.ttl"
VALID_PATH = ROOT / "tests" / "data" / "valido.ttl"

SHAPES = Graph().parse(SHAPES_PATH, format="turtle")
ONTOLOGY = Graph().parse(ONTO_PATH, format="turtle")


def run(turtle: str | None = None, *, include_ontology: bool = True):
    data = Graph()
    if include_ontology:
        data += ONTOLOGY
    if turtle:
        data.parse(data=turtle, format="turtle")
    elif not include_ontology:
        raise ValueError("no hay grafo de datos")
    conforms, report_graph, report_text = validate(
        data,
        shacl_graph=SHAPES,
        inference="none",
        abort_on_first=False,
        allow_warnings=True,
    )
    return conforms, report_graph, report_text


def load(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ShapesTests(unittest.TestCase):
    def assertViolation(self, turtle: str, message: str):
        conforms, _, text = run(turtle)
        self.assertFalse(conforms, text)
        self.assertIn(message, text)

    def assertConforms(self, turtle: str | None = None, *, include_ontology: bool = True):
        conforms, _, text = run(turtle, include_ontology=include_ontology)
        self.assertTrue(conforms, text)

    def test_ontologia_sin_instancias_conforme(self):
        self.assertConforms()

    def test_ejemplo_valido_conforme(self):
        self.assertConforms(load(VALID_PATH))

    def test_norma_sin_tipo(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ; arleko:jurisdiccion ex:nacion .
            """,
            "tipoNorma es obligatorio",
        )

    def test_norma_sin_jurisdiccion(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley .
            """,
            "jurisdiccion es obligatoria",
        )

    def test_norma_dos_jurisdicciones(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:caba a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion, ex:caba .
            """,
            "jurisdiccion admite un solo valor",
        )

    def test_unidad_sin_padre(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v a arleko:Version ; arleko:esVersionDe ex:ley .
            ex:art a arleko:UnidadNormativa ;
                arleko:perteneceANorma ex:ley ;
                arleko:tipoNivel arlekov:Nivel-Articulo ;
                arleko:tieneVersion ex:v .
            """,
            "esHijoDe es obligatorio",
        )

    def test_unidad_sin_norma(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v a arleko:Version ; arleko:esVersionDe ex:ley .
            ex:art a arleko:UnidadNormativa ;
                arleko:esHijoDe ex:ley ;
                arleko:tipoNivel arlekov:Nivel-Articulo ;
                arleko:tieneVersion ex:v .
            """,
            "perteneceANorma es obligatorio",
        )

    def test_unidad_sin_nivel(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v a arleko:Version ; arleko:esVersionDe ex:ley .
            ex:art a arleko:UnidadNormativa ;
                arleko:esHijoDe ex:ley ;
                arleko:perteneceANorma ex:ley ;
                arleko:tieneVersion ex:v .
            """,
            "tipoNivel es obligatorio",
        )

    def test_unidad_sin_version(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:art a arleko:UnidadNormativa ;
                arleko:esHijoDe ex:ley ;
                arleko:perteneceANorma ex:ley ;
                arleko:tipoNivel arlekov:Nivel-Articulo .
            """,
            "tieneVersion exige al menos una Version",
        )

    def test_version_sin_obra(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:v a arleko:Version .
            """,
            "esVersionDe es obligatorio",
        )

    def test_version_dos_obras(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:otra a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Decreto ;
                arleko:jurisdiccion ex:nacion .
            ex:v a arleko:Version ; arleko:esVersionDe ex:ley, ex:otra .
            """,
            "esVersionDe admite un solo valor",
        )

    def test_acto_sin_destino(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:acto a arleko:ActoModificatorio ;
                arleko:obraActuante ex:ley ;
                arleko:tipoModificacion arlekov:TipoModificacion-Derogacion .
            """,
            "obraDestino es obligatoria",
        )

    def test_referencia_sin_tipo(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:ref a arleko:Referencia ; arleko:fuenteReferencia ex:ley .
            """,
            "tipoReferencia es obligatorio",
        )

    def test_esquema_incorrecto(self):
        cases = [
            (
                "ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:Nivel-Articulo ; arleko:jurisdiccion ex:nacion .",
                "tipoNorma debe pertenecer a EsquemaTipoNorma",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion .
                ex:v a arleko:Version ; arleko:esVersionDe ex:ley .
                ex:art a arleko:UnidadNormativa ;
                    arleko:esHijoDe ex:ley ; arleko:perteneceANorma ex:ley ;
                    arleko:tipoNivel arlekov:TipoNorma-Ley ; arleko:tieneVersion ex:v .
                """,
                "tipoNivel debe pertenecer a EsquemaNivelUnidad",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion .
                ex:acto a arleko:ActoModificatorio ;
                    arleko:obraActuante ex:ley ; arleko:obraDestino ex:ley ;
                    arleko:tipoModificacion arlekov:TipoNorma-Ley .
                """,
                "tipoModificacion debe pertenecer a EsquemaTipoModificacion",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion .
                ex:ref a arleko:Referencia ;
                    arleko:fuenteReferencia ex:ley ;
                    arleko:tipoReferencia arlekov:TipoNorma-Ley .
                """,
                "tipoReferencia debe pertenecer a EsquemaTipoReferencia",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion .
                ex:ref a arleko:Referencia ;
                    arleko:fuenteReferencia ex:ley ;
                    arleko:tipoReferencia arlekov:TipoReferencia-Cita ;
                    arleko:modoReferencia arlekov:TipoNorma-Ley .
                """,
                "modoReferencia debe pertenecer a EsquemaModoReferencia",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion .
                ex:v a arleko:Version ; arleko:esVersionDe ex:ley ;
                    arleko:tipoVersion arlekov:TipoNorma-Ley .
                """,
                "tipoVersion debe pertenecer a EsquemaTipoVersion",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion ;
                    arleko:estadoVigenciaActual arlekov:EstadoModificacion-Modificada .
                """,
                "estadoVigenciaActual debe pertenecer a EsquemaEstadoLegal",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion ;
                    arleko:estadoAplicacionActual arlekov:EstadoLegal-Vigente .
                """,
                "estadoAplicacionActual debe pertenecer a EsquemaEstadoAplicacion",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion ;
                    arleko:estadoModificacionActual arlekov:EstadoLegal-Vigente .
                """,
                "estadoModificacionActual debe pertenecer a EsquemaEstadoModificacion",
            ),
            (
                "ex:nacion arleko:nivelJurisdiccion arlekov:TipoNorma-Ley .",
                "nivelJurisdiccion debe pertenecer a EsquemaNivelJurisdiccion",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion ;
                    arleko:estadoVerificacion arlekov:TipoNorma-Ley .
                """,
                "estadoVerificacion debe pertenecer a EsquemaEstadoVerificacion",
            ),
            (
                """
                ex:ley a arleko:Norma ; arleko:tipoNorma arlekov:TipoNorma-Ley ; arleko:jurisdiccion ex:nacion ;
                    arleko:modoPromulgacion arlekov:TipoNorma-Ley .
                """,
                "modoPromulgacion debe pertenecer a EsquemaModoPromulgacion",
            ),
        ]
        prefix = """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
        """
        for body, message in cases:
            with self.subTest(message=message):
                self.assertViolation(prefix + body, message)

    def test_intervalo_vacio(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v a arleko:Version ;
                arleko:esVersionDe ex:ley ;
                arleko:fechaDesde "2020-01-01"^^xsd:date ;
                arleko:fechaHasta "2020-01-01"^^xsd:date .
            """,
            "fechaDesde debe ser anterior a fechaHasta",
        )

    def test_versiones_solapadas(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v1 a arleko:Version ;
                arleko:esVersionDe ex:ley ;
                arleko:fechaDesde "2020-01-01"^^xsd:date ;
                arleko:fechaHasta "2020-08-01"^^xsd:date .
            ex:v2 a arleko:Version ;
                arleko:esVersionDe ex:ley ;
                arleko:fechaDesde "2020-06-01"^^xsd:date ;
                arleko:fechaHasta "2021-01-01"^^xsd:date .
            """,
            "intervalos solapados",
        )

    def test_version_anterior_de_otra_obra(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:otra a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Decreto ;
                arleko:jurisdiccion ex:nacion .
            ex:v1 a arleko:Version ; arleko:esVersionDe ex:ley .
            ex:v2 a arleko:Version ;
                arleko:esVersionDe ex:otra ;
                arleko:versionAnterior ex:v1 .
            """,
            "versionAnterior debe enlazar versiones de la misma obra",
        )

    def test_version_anterior_con_fechas_desordenadas(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v1 a arleko:Version ;
                arleko:esVersionDe ex:ley ;
                arleko:fechaDesde "2020-06-01"^^xsd:date ;
                arleko:fechaHasta "2020-09-01"^^xsd:date .
            ex:v2 a arleko:Version ;
                arleko:esVersionDe ex:ley ;
                arleko:fechaDesde "2020-01-01"^^xsd:date ;
                arleko:fechaHasta "2020-03-01"^^xsd:date ;
                arleko:versionAnterior ex:v1 .
            """,
            "fechaHasta de la versión anterior",
        )

    def test_ciclo_de_versiones(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v1 a arleko:Version ;
                arleko:esVersionDe ex:ley ;
                arleko:versionAnterior ex:v2 .
            ex:v2 a arleko:Version ;
                arleko:esVersionDe ex:ley ;
                arleko:versionAnterior ex:v1 .
            """,
            "versionAnterior no puede formar un ciclo",
        )

    def test_referencia_resuelta_sin_destino_es_advertencia(self):
        conforms, _, text = run(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:ref a arleko:Referencia ;
                arleko:fuenteReferencia ex:ley ;
                arleko:tipoReferencia arlekov:TipoReferencia-Cita ;
                arleko:estaResuelta true .
            """
        )
        self.assertTrue(conforms, text)
        self.assertIn("destinoReferencia es obligatorio", text)

    def test_referencia_no_resuelta_sin_texto_es_advertencia(self):
        conforms, _, text = run(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:ref a arleko:Referencia ;
                arleko:fuenteReferencia ex:ley ;
                arleko:tipoReferencia arlekov:TipoReferencia-Cita ;
                arleko:estaResuelta false .
            """
        )
        self.assertTrue(conforms, text)
        self.assertIn("textoDestinoNoResuelto es obligatorio", text)

    def test_version_fuente_de_otra_obra(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:otra a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Decreto ;
                arleko:jurisdiccion ex:nacion .
            ex:v a arleko:Version ; arleko:esVersionDe ex:otra .
            ex:ref a arleko:Referencia ;
                arleko:fuenteReferencia ex:ley ;
                arleko:tipoReferencia arlekov:TipoReferencia-Cita ;
                arleko:versionFuenteReferencia ex:v .
            """,
            "versionFuenteReferencia debe ser una versión de fuenteReferencia",
        )

    def test_inversa_contradictoria(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:otra a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Decreto ;
                arleko:jurisdiccion ex:nacion ;
                arleko:tieneUnidad ex:art .
            ex:v a arleko:Version ; arleko:esVersionDe ex:ley .
            ex:art a arleko:UnidadNormativa ;
                arleko:esHijoDe ex:ley ;
                arleko:perteneceANorma ex:ley ;
                arleko:tipoNivel arlekov:Nivel-Articulo ;
                arleko:tieneVersion ex:v .
            """,
            "tieneUnidad no coincide con perteneceANorma",
        )

    def test_inversa_muchos_a_muchos(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion ;
                arleko:modifica ex:otra .
            ex:otra a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Decreto ;
                arleko:jurisdiccion ex:nacion ;
                arleko:modificadaPor ex:tercera .
            ex:tercera a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Resolucion ;
                arleko:jurisdiccion ex:nacion .
            """,
            "modifica no coincide con modificadaPor",
        )

    def test_clases_disjuntas(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:mixto a arleko:Norma, arleko:Version ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion ;
                arleko:esVersionDe ex:ley .
            """,
            "dos clases disjuntas",
        )

    def test_tipos_de_datos(self):
        cases = [
            ('arleko:fechaSancion "2020-01-01"', "fechaSancion debe ser xsd:date"),
            ('arleko:anioNorma "2020"^^xsd:integer', "anioNorma debe ser xsd:gYear"),
            ('arleko:esTratadoDDHH "no"', "esTratadoDDHH debe ser xsd:boolean"),
            ('arleko:urlPublicacion "https://example.org/ley"', "urlPublicacion debe ser xsd:anyURI"),
        ]
        prefix = """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion ;
        """
        for extra, message in cases:
            with self.subTest(message=message):
                self.assertViolation(prefix + extra + " .", message)

    def test_posicion_y_documento_de_version(self):
        base = """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v a arleko:Version ; arleko:esVersionDe ex:ley ;
        """
        self.assertViolation(base + 'arleko:posicion "1"^^xsd:integer .', "posicion debe ser xsd:positiveInteger")
        self.assertViolation(
            base + 'arleko:numeroBase "0"^^xsd:integer .',
            "numeroBase debe ser xsd:nonNegativeInteger",
        )
        self.assertViolation(
            base + 'arleko:documentoFuente "https://example.org/a" .',
            "documentoFuente debe ser xsd:anyURI",
        )

    def test_texto_ordenado_booleano(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion .
            ex:v a arleko:Version ;
                arleko:esVersionDe ex:ley ;
                arleko:esTextoOrdenado "si" .
            """,
            "esTextoOrdenado debe ser xsd:boolean",
        )

    def test_dos_valores_funcionales(self):
        self.assertViolation(
            """
            @prefix arleko: <https://w3id.org/arleko#> .
            @prefix arlekov: <https://w3id.org/arleko/vocab#> .
            @prefix ex: <https://example.org/arleko-test#> .
            ex:nacion a arleko:Jurisdiccion .
            ex:ley a arleko:Norma ;
                arleko:tipoNorma arlekov:TipoNorma-Ley ;
                arleko:jurisdiccion ex:nacion ;
                arleko:estadoVerificacion arlekov:EstadoVerificacion-FuenteOficial,
                    arlekov:EstadoVerificacion-NoVerificado .
            """,
            "estadoVerificacion admite un solo valor",
        )


if __name__ == "__main__":
    unittest.main()
