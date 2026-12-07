# AR-LEKO — Ontología del sistema jurídico argentino

**Ontology of the Argentine Legal System.** Ontología OWL 2 del sistema jurídico argentino, en su dimensión normativa. Es un esquema de la web semántica para construir grafos de conocimiento sobre leyes y alimentar con ellos sistemas de recuperación aumentada (RAG). Versión 1.3.0. Licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Idiomas: castellano (`es`), inglés (`en`) y portugués (`pt`).

**Comentário (português).** A AR-LEKO é uma ontologia OWL 2 do sistema jurídico argentino, na sua dimensão normativa. Descreve leis e demais normas, a sua estrutura, as suas versões, as suas modificações, as suas referências, os órgãos que as editam e a jurisdição e o território em que se situam. É um esquema da web semântica para construir grafos de conhecimento sobre leis e alimentar com eles sistemas de geração aumentada por recuperação (RAG).

Palabras clave: sistema jurídico argentino, leyes argentinas, ontologia, leis argentinas, OWL 2, web semántica, web semântica, grafo de conocimiento, RAG, SKOS, ELI.

| Identificador | URL |
| :--- | :--- |
| IRI de la ontología | <https://w3id.org/arleko> |
| IRI de la versión 1.3.0 | <https://w3id.org/arleko/1.3.0> |
| Prefijo `arleko:` | `https://w3id.org/arleko#` |
| Prefijo `arlekov:` | `https://w3id.org/arleko/vocab#` |
| Documentación HTML | <https://ar-leko.github.io/ar-leko-ontology/> |
| Turtle vigente | <https://ar-leko.github.io/ar-leko-ontology/ontology/arleko.ttl> |
| JSON-LD vigente | <https://ar-leko.github.io/ar-leko-ontology/ontology/arleko.jsonld> |
| RDF/XML vigente | <https://ar-leko.github.io/ar-leko-ontology/ontology/arleko.rdf> |
| N-Triples vigente | <https://ar-leko.github.io/ar-leko-ontology/ontology/arleko.nt> |
| Turtle 1.3.0 | <https://ar-leko.github.io/ar-leko-ontology/1.3.0/arleko.ttl> |
| Formas SHACL | <https://github.com/ar-leko/ar-leko-ontology/blob/main/shapes/arleko-shapes.ttl> |
| Citación | <https://github.com/ar-leko/ar-leko-ontology/blob/main/CITATION.cff> |
| Repositorio | <https://github.com/ar-leko/ar-leko-ontology> |
| Autoría | <https://github.com/ar-leko> |
| Resumen para modelos | <https://ar-leko.github.io/ar-leko-ontology/llms.txt> |

```turtle
@prefix arleko:  <https://w3id.org/arleko#> .
@prefix arlekov: <https://w3id.org/arleko/vocab#> .
```

Un agente debe pedir `https://w3id.org/arleko` con `Accept: text/turtle`, `application/ld+json`, `application/rdf+xml` o `application/n-triples`. La respuesta es `303 See Other` hacia la serialización. Sin ese encabezado, o con el de un navegador, la respuesta es la documentación HTML. `https://w3id.org/arleko/vocab` entrega el mismo documento: los conceptos controlados están definidos ahí. El resumen corto para modelos de lenguaje está en <https://ar-leko.github.io/ar-leko-ontology/llms.txt>.

---

## 1. Qué es AR-LEKO

AR-LEKO es una ontología OWL 2 del sistema jurídico argentino. Cubre su dimensión normativa: las leyes y las demás normas del país, de cualquier nivel y de cualquier órgano que las dicte.

Describe la norma como obra —Constitución, tratado, ley, código, decreto, resolución, circular u ordenanza—, sus unidades internas (libro, título, capítulo, artículo, inciso, anexo), las versiones fechadas de un mismo texto, los actos que la modifican, derogan, suspenden, corrigen o reglamentan, las referencias de una norma a otra, la edición del boletín oficial, el órgano emisor, la jurisdicción, la unidad territorial y el sujeto regulado. Los valores de clasificación están en vocabularios SKOS: tipo de norma, nivel de la unidad, tipo de modificación, estados, nivel de jurisdicción, unidad territorial y ámbito marítimo, entre otros.

Esas piezas se enlazan de forma explícita. La norma tiene un tipo y una jurisdicción, y se divide en unidades que le pertenecen. Cada unidad tiene versiones, y cada versión es la expresión de una obra en un intervalo de fechas. El acto modificatorio conecta la obra que actúa con la obra afectada. La referencia conecta una fuente con un destino. Sanción, promulgación y emisión son relaciones distintas. Vigencia, aplicación y modificación son tres estados que pueden darse a la vez. La jurisdicción y la unidad territorial nombran dimensiones distintas del mismo ámbito.

AR-LEKO es un esquema de la web semántica, no un corpus cargado de leyes. Con datos que respeten el esquema se construyen grafos de conocimiento sobre leyes y se alimentan sistemas de recuperación aumentada (RAG) y otras aplicaciones que consumen RDF. Las serializaciones son Turtle, JSON-LD, RDF/XML y N-Triples. Los identificadores son permanentes, los vocabularios de clasificación son SKOS y hay alineaciones puntuales con ELI.

El esquema importa porque fija la identidad de una ley, de su artículo, de cada versión y del vínculo con otra norma. Varios grafos y sistemas de consulta pueden referirse a las mismas cosas y seguir el historial de los cambios.

El archivo de la ontología no trae el texto oficial de la legislación. La vigencia que se anota es un dato del grafo, no una certificación, y la interpretación jurídica queda a cargo de quien aplica el derecho. Las causas, los expedientes y los procedimientos judiciales quedan fuera de esta versión. La calidad de cada grafo depende de las fuentes, de la extracción y de la curación.

## 2. Modelo conceptual

### 2.1. Clases principales

| Clase | Qué representa |
| :--- | :--- |
| `arleko:ObraJuridica` | Obra jurídica estable que puede tener versiones, ser modificada, derogada o citada. |
| `arleko:Norma` | Instrumento jurídico: constitución, tratado, ley, código, decreto, resolución, circular u ordenanza, entre otros. |
| `arleko:UnidadNormativa` | División estructural de una norma: libro, título, capítulo, artículo, inciso, apartado o anexo. |
| `arleko:Version` | Expresión textual o temporal de una obra jurídica. |
| `arleko:VersionConsolidada` | Versión consolidada de una obra jurídica. |
| `arleko:ActoModificatorio` | Acto que modifica, deroga, suspende, corrige o produce otro efecto sobre una obra jurídica. |
| `arleko:Referencia` | Referencia de una obra o versión jurídica a otra obra jurídica. |
| `arleko:EdicionBoletinOficial` | Edición de un boletín oficial en la que puede publicarse una norma. |
| `arleko:OrganoEmisor` | Institución o autoridad que interviene en la emisión, sanción o promulgación de una norma. |
| `arleko:Jurisdiccion` | Orden jurídico o ámbito jurisdiccional, por ejemplo nacional, provincial, CABA o municipal. |
| `arleko:SujetoRegulado` | Persona o entidad destinataria de una norma. |
| `arleko:UnidadTerritorial` | Unidad geográfica o administrativa del territorio. |

`arleko:Jurisdiccion` y `arleko:UnidadTerritorial` no se declaran clases disjuntas. Una provincia, por ejemplo, puede representarse como unidad territorial y también servir de referente a una jurisdicción. Ambas clases describen dimensiones diferentes de una misma entidad.

### 2.2. Propiedades principales

**Estructura normativa**
- `esParteDe` / `tieneParte`
- `esHijoDe` / `tieneHijo`
- `perteneceANorma` / `tieneUnidad`

**Versionado**
- `esVersionDe` / `tieneVersion`
- `versionAnterior` / `versionSiguiente`
- `tipoVersion`
- `fechaDesde` / `fechaHasta`

**Modificaciones y efectos jurídicos**
- `obraActuante` / `realizaActo`
- `obraDestino` / `afectadaPorActo`
- `produceVersion` / `creadaPorActo`
- `cierraVersion` / `cerradaPorActo`
- `modifica`, `enmienda`, `deroga`, `reemplaza`, `suspende`, `corrige` y `reglamenta`

**Referencias**
- `fuenteReferencia`
- `destinoReferencia`
- `versionFuenteReferencia`
- `versionDestinoReferencia`
- `tipoReferencia`
- `modoReferencia`

**Clasificación, jurisdicción y territorio**
- `tipoNorma`, `tipoNivel`, `materia`
- `jurisdiccion`, `jurisdiccionPadre`, `nivelJurisdiccion`
- `tipoUnidadTerritorial`, `unidadTerritorialPadre`, `ambitoTerritorial`
- `sujetoDestinatario`, `tipoSujeto`

**Órganos y publicación**
- `emitidaPor`, `sancionadaPor`, `promulgadaPor`
- `publicadaEn`, `modoPromulgacion`
- `tipoOrgano`, `organismoPadre`, `predecesorOrgano`, `sucesorOrgano`

Las propiedades `sancionadaPor`, `promulgadaPor` y `emitidaPor` representan intervenciones jurídicas diferentes y no deben utilizarse como equivalentes.

### 2.3. Propiedades de datos

Entre las propiedades de datos principales se encuentran:

- **Identificación:** `identificadorLocal`, `identificadorExterno`, `idInfoLEG`, `idSAIJ`, `numeroNorma`, `anioNorma`, `designacionOficial`.
- **Títulos y descripciones:** `titulo`, `tituloCorto`, `nombrePopular`, `descripcion`, `resumenEjecutivo`.
- **Fechas normativas:** `fechaNorma`, `fechaSancion`, `fechaPromulgada`, `fechaDictada`, `fechaPublicacion`, `fechaEntradaVigencia`, `fechaCeseVigencia`, `fechaVeto`, `fechaFirmaTratado`, `fechaRatificacion`.
- **Contenido y temporalidad de versiones:** `fechaDesde`, `fechaHasta`, `texto`, `epigrafe`, `etiquetaNumero`, `numeroBase`, `sufijoNumero`, `posicion`, `documentoFuente`, `esTextoOrdenado`.
- **Evidencia de modificaciones y referencias:** `vigenteDesde`, `textoEvidencia`, `textoAncla`, `estaResuelta`, `textoDestinoNoResuelto`, `confianzaExtraccion`.
- **Boletines y órganos:** `nombreBoletin`, `numeroEdicion`, `fechaEdicion`, `denominacionAnterior`, `fechaInicioActividad`, `fechaCeseActividad`, `codigoOrgano`.

La lista anterior resume propiedades representativas; no constituye un inventario exhaustivo de todas las propiedades definidas en el archivo Turtle.

## 3. Sanción, promulgación y emisión de normas

En el procedimiento de formación de las leyes argentinas conviene distinguir tres momentos y responsabilidades:

1. **Sanción:** el órgano legislativo aprueba el proyecto de ley.
2. **Promulgación:** el Poder Ejecutivo promulga la ley, de forma expresa o tácita, según corresponda.
3. **Publicación:** la norma se publica en el boletín oficial correspondiente.

Por ello, AR-LEKO distingue:

| Propiedad | Uso |
| :--- | :--- |
| `arleko:sancionadaPor` | Órgano legislativo que sanciona una ley. |
| `arleko:promulgadaPor` | Poder Ejecutivo que promulga una ley. |
| `arleko:emitidaPor` | Autoridad que dicta directamente un acto, por ejemplo una resolución administrativa. |

El Congreso Nacional, las legislaturas provinciales y los concejos deliberantes pueden modelarse como `arleko:OrganoEmisor` por su rol institucional dentro del modelo. Sin embargo, para una ley debe utilizarse `sancionadaPor` para identificar al órgano legislativo, y no `emitidaPor`.

## 4. Jurisdicciones y unidades territoriales

AR-LEKO diferencia el orden jurídico (`Jurisdiccion`) de la unidad territorial (`UnidadTerritorial`). La relación `unidadTerritorialPadre` permite representar jerarquías territoriales, por ejemplo municipio → departamento o partido → provincia → Nación, cuando esa estructura corresponda a la jurisdicción concreta.

El modelo contempla conceptos territoriales como Nación, provincia, Ciudad Autónoma de Buenos Aires, municipio, departamento, partido y comuna. La estructura administrativa no es uniforme en todo el país: debe completarse con fuentes oficiales específicas de cada jurisdicción y no asumirse una jerarquía única e invariable.

### 4.1. Ámbitos marítimos

El esquema `EsquemaAmbitoMaritimo` permite describir espacios marítimos relevantes para el ámbito territorial de una norma, entre ellos:

- `AmbitoMaritimo-MarTerritorial`
- `AmbitoMaritimo-ZonaContigua`
- `AmbitoMaritimo-ZonaEconomicaExclusiva`
- `AmbitoMaritimo-PlataformaContinental`
- `AmbitoMaritimo-AltaMar`

La inclusión de `AltaMar` es descriptiva: identifica un contexto geográfico y no implica soberanía ni jurisdicción argentina sobre alta mar. El régimen jurídico aplicable debe representarse e interpretarse por separado.

## 5. Estados de una norma: tres dimensiones independientes

### 5.1. Cambio de modelado en la versión 1.3.0

La versión 1.3.0 separa tres dimensiones que antes estaban agrupadas en un único estado legal. Esta modificación evita tratar como mutuamente excluyentes situaciones que pueden coexistir. Por ejemplo, una norma puede estar vigente, haber sido modificada y tener su aplicación suspendida en un período determinado.

| Dimensión | Propiedad | Qué describe |
| :--- | :--- | :--- |
| Vigencia | `estadoVigenciaActual` | Si la norma está vigente, derogada, anulada, caduca o pendiente de entrada en vigor, entre otros estados de vigencia. |
| Aplicación | `estadoAplicacionActual` | Si la aplicación de la norma es aplicable o está suspendida. |
| Modificación | `estadoModificacionActual` | Si la norma ha sido modificada o no, como dimensión de su historial de cambios. |

`estadoLegalActual` se conserva en la versión 1.3.0 como propiedad obsoleta (`deprecated`) para facilitar compatibilidad con datos anteriores. Los nuevos conjuntos de datos deben utilizar las tres propiedades específicas.

### 5.2. Esquemas de conceptos

Los estados se organizan en esquemas SKOS separados:

- `EsquemaEstadoLegal`: estados relacionados con la vigencia.
- `EsquemaEstadoAplicacion`: estados relacionados con la aplicabilidad.
- `EsquemaEstadoModificacion`: estados relacionados con el historial de modificaciones.

En particular, `EstadoModificacion-Modificada` pertenece a `EsquemaEstadoModificacion`, no al esquema de vigencia. Del mismo modo, `EstadoAplicacion-Suspendida` pertenece al esquema de aplicabilidad. Una suspensión de aplicación no significa necesariamente que la norma haya dejado de estar formalmente vigente.

La clasificación de una norma debe basarse en evidencia jurídica y documental. La ontología permite registrar los estados y sus relaciones, pero no determina automáticamente sus consecuencias jurídicas.

## 6. Vocabularios controlados

La ontología utiliza SKOS para organizar clasificaciones y listas de conceptos controlados. La versión 1.3.0 incluye esquemas para:

- Tipos de normas (`EsquemaTipoNorma`).
- Niveles de unidades normativas (`EsquemaNivelUnidad`).
- Tipos de modificación (`EsquemaTipoModificacion`).
- Tipos y modos de referencia (`EsquemaTipoReferencia`, `EsquemaModoReferencia`).
- Vigencia, aplicación y modificación (`EsquemaEstadoLegal`, `EsquemaEstadoAplicacion`, `EsquemaEstadoModificacion`).
- Tipos de versión (`EsquemaTipoVersion`).
- Niveles de jurisdicción (`EsquemaNivelJurisdiccion`).
- Unidades territoriales (`EsquemaUnidadTerritorial`).
- Ámbitos marítimos (`EsquemaAmbitoMaritimo`).
- Tipos de órgano (`EsquemaTipoOrgano`).
- Modos de promulgación (`EsquemaModoPromulgacion`).

## 7. Alineación con estándares externos

AR-LEKO reutiliza vocabularios externos y puede convivir con los sistemas de información jurídica latinoamericanos.

- **SKOS:** `skos:Concept`, `skos:ConceptScheme`, `skos:inScheme`, `skos:prefLabel`, `skos:definition`, `skos:broader` y otros términos relacionados.
- **ELI (European Legislation Identifier):** determinadas clases y propiedades, entre ellas `eli:LegalResource`, `eli:LegalExpression`, `eli:LegalResourceSubdivision`, `eli:amends`, `eli:repeals`, `eli:cites`, `eli:based_on`, `eli:corrects`, `eli:has_part` y `eli:is_part_of`.
- **Sistemas latinoamericanos:** `idInfoLEG` e `idSAIJ` conservan los identificadores de InfoLEG y del SAIJ. `identificadorExterno` guarda el identificador de otro catálogo oficial de la región, como LexML en Brasil o el sistema de información legislativa de otro país. Las etiquetas en castellano y en portugués, y los tipos de norma del derecho continental —ley, decreto, código, resolución, ordenanza, tratado—, permiten describir instrumentos equivalentes de otros ordenamientos latinoamericanos junto con las normas argentinas.

La versión actual referencia los IRI canónicos de SKOS y de ELI, y utiliza alineaciones seleccionadas mediante `rdfs:subClassOf` y `rdfs:subPropertyOf`. No declara `owl:imports` de las ontologías completas de SKOS o ELI, ni de los sistemas latinoamericanos. Las aplicaciones que necesiten todos los axiomas externos deberán cargar esos vocabularios por separado.

Esta reutilización no implica certificación formal por ELI, por InfoLEG, por el SAIJ ni por los demás sistemas de la región, ni equivalencia completa entre AR-LEKO y esos vocabularios.

## 8. Identificadores y versionado

Los identificadores de la versión 1.3.0 son:

- IRI de la ontología: `https://w3id.org/arleko`
- IRI de versión: `https://w3id.org/arleko/1.3.0`
- Namespace de entidades AR-LEKO: `https://w3id.org/arleko#`
- Namespace de vocabularios AR-LEKO: `https://w3id.org/arleko/vocab#`

El IRI de la ontología se mantiene estable entre versiones. El IRI de versión cambia con cada release. El repositorio identifica el código y los archivos publicados; la identidad de la ontología es `https://w3id.org/arleko`.

## 9. Ejemplo de datos

El siguiente ejemplo es ilustrativo. No representa una norma real ni afirma cuál es su estado jurídico actual.

```turtle
@prefix arleko: <https://w3id.org/arleko#> .
@prefix arlekov: <https://w3id.org/arleko/vocab#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://data.example.org/jurisdiction/nation>
    a arleko:Jurisdiccion .

<https://data.example.org/norm/example-law>
    a arleko:Norma ;
    arleko:tipoNorma arlekov:TipoNorma-Ley ;
    arleko:jurisdiccion <https://data.example.org/jurisdiction/nation> ;
    arleko:numeroNorma "12345" ;
    arleko:anioNorma "2020"^^xsd:gYear ;
    arleko:estadoVigenciaActual arlekov:EstadoLegal-Vigente ;
    arleko:estadoAplicacionActual arlekov:EstadoAplicacion-Aplicable ;
    arleko:estadoModificacionActual arlekov:EstadoModificacion-Modificada .
```

Este fragmento es conforme con las formas de `Norma` de la sección 10 cuando el grafo de datos incluye la ontología. En conjuntos de datos de producción, los IRI de las instancias deben seguir una política estable de identificación. Siempre que sea posible, deben conservarse los identificadores oficiales, las URL de las fuentes y los datos de procedencia.

## 10. Validación

Las formas SHACL de datos están en `shapes/arleko-shapes.ttl`. Comprueban instancias, no el archivo de la ontología. El grafo de datos debe incluir `ontology/arleko-1.3.0.ttl`: ahí están los `skos:inScheme` y las subclases. pySHACL se ejecutó sin inferencia OWL. Una advertencia no invalida el informe; un incumplimiento sí.

El archivo de la ontología, sin instancias, es conforme. También lo es `tests/data/valido.ttl`, un grafo de ejemplo con norma, unidad, dos versiones contiguas, acto modificatorio y referencia. La batería `tests/test_shapes.py` tiene 29 pruebas y terminó sin fallos.

Para repetirla:

```bash
python3 -m venv .venv
.venv/bin/pip install pyshacl
.venv/bin/python -m unittest tests.test_shapes
```

El perfil cubre estas comprobaciones:

- `Norma`: `tipoNorma` y `jurisdiccion` obligatorios, únicos y del tipo indicado.
- `UnidadNormativa`: `esHijoDe`, `perteneceANorma` y `tipoNivel` obligatorios y únicos; al menos una `Version`.
- `Version`: exactamente un `esVersionDe`. Si existen `fechaDesde` y `fechaHasta`, la primera es anterior a la segunda. Dos versiones de la misma obra no pueden solapar esos intervalos. `versionAnterior` y `versionSiguiente` enlazan versiones de la misma obra, respetan ese orden de fechas y no forman ciclos.
- `ActoModificatorio`: `obraActuante`, `obraDestino` y `tipoModificacion` obligatorios y únicos.
- `Referencia`: `fuenteReferencia` y `tipoReferencia` obligatorios y únicos. Si `estaResuelta` es verdadera falta `destinoReferencia`, o si es falsa falta `textoDestinoNoResuelto`, el resultado es una advertencia. `versionFuenteReferencia` y `versionDestinoReferencia` tienen que ser versiones de la fuente y del destino.
- Como máximo un valor en las propiedades funcionales de objeto, entre ellas `tipoNorma`, `jurisdiccion`, `esVersionDe`, los tres estados actuales y `versionAnterior`.
- Pertenencia al esquema SKOS de `tipoNorma`, `tipoNivel`, `tipoModificacion`, `tipoReferencia`, `modoReferencia`, `tipoVersion`, `estadoVigenciaActual`, `estadoAplicacionActual`, `estadoModificacionActual`, `nivelJurisdiccion`, `estadoVerificacion` y `modoPromulgacion`.
- Si las dos direcciones de una inversa están afirmadas, no pueden contradecirse. Omitir la inversa no es un incumplimiento.
- Un mismo nodo no puede ser a la vez instancia de dos de estas clases: `Norma`, `UnidadNormativa`, `Version`, `ActoModificatorio`, `Referencia`, `EdicionBoletinOficial`, `OrganoEmisor` y `SujetoRegulado`.
- Tipos literales de fechas (`xsd:date`), `anioNorma` (`xsd:gYear`), booleanos, `confianzaExtraccion` (`xsd:decimal`), `posicion` (`xsd:positiveInteger`), `numeroBase` (`xsd:nonNegativeInteger`) y los IRI `documentoFuente` y `urlPublicacion`.

El Turtle vigente se parseó con RDFLib: 2.016 tripletas, 12 clases, 76 propiedades de objeto, 50 propiedades de datos y 113 conceptos SKOS. Esa comprobación confirma que el archivo es Turtle válido. La validación SHACL de la sección 10 ya está implementada y las 29 pruebas pasan.

La ontología está validada con [OOPS!](https://oops.linkeddata.es/) (OntOlogy Pitfall Scanner). El escaneo del 7 de diciembre de 2026, sobre `ontology/arleko-1.3.0.ttl` en RDF/XML, no reportó advertencias ni el pitfall crítico P19. Se corrigió el dominio de `arleko:materia`: antes tenía dos `rdfs:domain` (`ObraJuridica` y `UnidadNormativa`), que en OWL se interpretan como intersección; quedó un solo dominio `arleko:ObraJuridica`, suficiente porque `UnidadNormativa` es subclase. Quedan hallazgos menores o esperados: P08 (faltan `rdfs:comment` en elementos que sí tienen `rdfs:label` en `es`, `en` y `pt`), P11 (inversas sin dominio o rango propios), P13 (propiedades hacia conceptos SKOS sin inversa) y P34/P35 (clases y propiedades de SKOS y ELI sin tipado local, por alineación externa).

## 11. Límites del modelo y trabajo futuro

- AR-LEKO describe el sistema jurídico argentino por sus normas y por las relaciones que las organizan. Esta versión no cubre instituciones judiciales, causas, expedientes, pruebas, sentencias ni procedimientos.
- Los valores de `rangoJerarquico` asociados a tipos de normas son una ayuda de clasificación, no una regla universal para resolver conflictos normativos.
- Las jerarquías territoriales pueden variar entre provincias.
- Los efectos jurídicos de la derogación, suspensión, nulidad y las disposiciones transitorias dependen del derecho aplicable y del contenido del acto correspondiente. La ontología registra clasificaciones y relaciones; no decide automáticamente esos efectos.
- El perfil SHACL de la sección 10 es el núcleo común. Cada fuente de ingestión puede añadir otro perfil: no todos los campos son obligatorios para todos los tipos de instrumentos, y `confianzaExtraccion` queda para ese perfil de datos.

---

## English summary

**AR-LEKO (Ontology of the Argentine Legal System), version 1.3.0**, is an OWL 2 ontology serialized in RDF 1.1 Turtle. It describes the Argentine legal system in its normative dimension: laws and other norms, their internal structure, dated versions, amending acts, cross-references, issuing authorities, jurisdictions, territorial units and official-gazette publications. It is a semantic web schema for building knowledge graphs of laws and for feeding those graphs to retrieval-augmented generation (RAG) systems. Spanish is the primary language, with English and Portuguese labels for interoperability.

The main modeling improvement in version 1.3.0 is the separation of legal status into three independent dimensions: **validity** (`estadoVigenciaActual`), **applicability** (`estadoAplicacionActual`) and **amendment history** (`estadoModificacionActual`). The former `estadoLegalActual` property remains only as deprecated compatibility support. The release also clarifies the distinction between jurisdiction and territory, the treatment of the high seas, and selected alignments with SKOS and ELI. Latin American legal-information systems are linked by identifier: InfoLEG and SAIJ have dedicated properties, and `identificadorExterno` carries the identifier of another official catalog in the region.

Canonical IRI: <https://w3id.org/arleko>. Version IRI: <https://w3id.org/arleko/1.3.0>. Prefixes: `arleko:` = `https://w3id.org/arleko#`, `arlekov:` = `https://w3id.org/arleko/vocab#`. Current Turtle: <https://ar-leko.github.io/ar-leko-ontology/ontology/arleko.ttl>. HTML documentation: <https://ar-leko.github.io/ar-leko-ontology/>. Request the canonical IRI with `Accept: text/turtle`, `application/ld+json`, `application/rdf+xml` or `application/n-triples` to receive that serialization through a `303` redirect.

The current Turtle file parses with RDFLib: **2,016 triples, 12 named classes, 76 object properties, 50 datatype properties and 113 SKOS concepts**. SHACL validation is implemented in `shapes/arleko-shapes.ttl` and was run with pySHACL, without OWL inference. The ontology file alone conforms, and so does `tests/data/valido.ttl`. The suite `tests/test_shapes.py` has 29 tests and passed. The ontology was also validated with [OOPS!](https://oops.linkeddata.es/); after fixing the multiple-domain axiom on `arleko:materia`, no critical pitfalls remain.

## Resumo em português

**AR-LEKO (Ontologia do sistema jurídico argentino), versão 1.3.0**, é uma ontologia OWL 2 serializada em RDF 1.1 Turtle. Descreve o sistema jurídico argentino na sua dimensão normativa: leis e demais normas, a sua estrutura interna, versões datadas, atos modificatórios, referências cruzadas, órgãos emissores, jurisdições, unidades territoriais e publicações no boletim oficial. É um esquema da web semântica para construir grafos de conhecimento sobre leis e para alimentar com esses grafos sistemas de geração aumentada por recuperação (RAG). O castelhano é o idioma principal, com etiquetas em inglês e em português para interoperabilidade.

A principal mudança de modelagem da versão 1.3.0 separa o estado jurídico em três dimensões independentes: **vigência** (`estadoVigenciaActual`), **aplicação** (`estadoAplicacionActual`) e **histórico de modificação** (`estadoModificacionActual`). A propriedade anterior `estadoLegalActual` permanece apenas como compatibilidade obsoleta. A versão também distingue jurisdição e território, trata o alto-mar como espaço geográfico e declara alinhamentos selecionados com SKOS e ELI. Os sistemas latino-americanos de informação jurídica ligam-se por identificador: InfoLEG e SAIJ têm propriedades próprias, e `identificadorExterno` guarda o identificador de outro catálogo oficial da região.

IRI canônico: <https://w3id.org/arleko>. IRI da versão: <https://w3id.org/arleko/1.3.0>. Prefixos: `arleko:` = `https://w3id.org/arleko#`, `arlekov:` = `https://w3id.org/arleko/vocab#`. Turtle vigente: <https://ar-leko.github.io/ar-leko-ontology/ontology/arleko.ttl>. Documentação HTML: <https://ar-leko.github.io/ar-leko-ontology/>. Resumo para modelos: <https://ar-leko.github.io/ar-leko-ontology/llms.txt>. Um pedido ao IRI canônico com `Accept: text/turtle`, `application/ld+json`, `application/rdf+xml` ou `application/n-triples` recebe essa serialização por um redirecionamento `303`.

O Turtle vigente foi analisado com RDFLib: **2.016 triplas, 12 classes, 76 propriedades de objeto, 50 propriedades de dados e 113 conceitos SKOS**. A validação SHACL está implementada em `shapes/arleko-shapes.ttl` e foi executada com pySHACL, sem inferência OWL. O arquivo da ontologia, sozinho, está conforme, tal como `tests/data/valido.ttl`. A suíte `tests/test_shapes.py` tem 29 testes e passou. A ontologia também foi validada com [OOPS!](https://oops.linkeddata.es/); após corrigir o domínio múltiplo de `arleko:materia`, não restam pitfalls críticos.
