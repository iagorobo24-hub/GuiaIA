<div align="center">
  <img src="assets/guiaia-hero.svg" alt="GuiaIA — Tu mundo. Una IA a tu lado." width="100%">
  <h1>GuiaIA</h1>
  <p><strong>Proyecto de investigación de un compañero para Minecraft Java y herramientas MCP de solo lectura.</strong></p>
  <p><a href="README.md">English</a> · <a href="docs/GETTING_STARTED.md">Primeros pasos</a> · <a href="docs/FEATURE_STATUS.md">Estado de capacidades</a> · <a href="docs/ARCHITECTURE.md">Arquitectura</a></p>
  <p>
    <a href="https://github.com/iagorobo24-hub/GuiaIA/releases/tag/v1.1.0"><img src="https://img.shields.io/github/v/release/iagorobo24-hub/GuiaIA?style=flat-square" alt="Versión pública"></a>
    <a href="https://github.com/iagorobo24-hub/GuiaIA/actions/workflows/ci.yml"><img src="https://github.com/iagorobo24-hub/GuiaIA/actions/workflows/ci.yml/badge.svg" alt="CI Python"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-55b6dc?style=flat-square" alt="Licencia MIT"></a>
    <img src="https://img.shields.io/badge/Python-3.11%2B-blue?style=flat-square" alt="Python 3.11+">
    <img src="https://img.shields.io/badge/Node.js-22%2B-339933?style=flat-square" alt="Node.js 22+">
    <img src="https://img.shields.io/badge/estado-vista%20previa-orange?style=flat-square" alt="Vista previa para desarrollo">
  </p>
</div>

## Empieza aquí: prueba GuiaIA sin Minecraft

Clona el código público y ejecuta el ejemplo offline con Python 3.11 o superior. No necesita instalar paquetes, Java, Node.js, Minecraft, cuentas, claves de API ni levantar un servidor.

```sh
git clone https://github.com/iagorobo24-hub/GuiaIA.git
cd GuiaIA
python -B examples/offline_demo.py
```

El script ejercita el gestor real de mensajes MCP contra métricas **sintéticas** y canales en memoria. Devuelve un JSON con:

| Observación | Resultado esperado |
| --- | --- |
| Negociación MCP | `2025-11-25` y cinco herramientas registradas |
| Rendimiento sintético | 61,5 MSPT / 16,2 TPS / 342 entidades, `metrics_live: false` |
| Diagnóstico | Hallazgos heurísticos, `production_changes: 0` |
| Propuesta de recogida | Tres troncos de roble, `mode: proposal_only`, `executed: false` |
| Cantidad no admitida | Rechazada, `unsupported_command_denied: true` |

Es una prueba **PASS SIMULADO**, no una partida ni un vídeo de Minecraft. El ejemplo no arranca ningún servidor, modifica mundos ni ejecuta planes.

## Qué contiene el repositorio

| Componente | Finalidad | Alcance |
| --- | --- | --- |
| [Puerta MCP en Python](src/guiaia/) | Herramientas locales stdio de observación acotada, diagnóstico y propuestas de recogida en español | Solo lectura o propuesta; sin ejecución ni comandos arbitrarios |
| [Companion Node](companion/) | Investigación con Mineflayer: movimiento, inventario, crafteo, planos, Cobblemon, acciones tipadas y diarios de recuperación | QA aislado y vista previa; no es una beta multijugador lista para usuarios |
| [Observador Fabric](fabric-observer/) | Telemetría agregada de un chunk cargado y puente de identidad firmado opcional | Minecraft Java 1.21.1; instalación y autenticación autorizadas por separado |
| [Esquemas](schemas/v1/) y [pruebas](tests/) | Contratos de datos acotados y regresiones | Consultar la salida del ejecutor actual, no contar resultados históricos como actuales |

Diferenciamos pruebas simuladas/unitarias, verificaciones de sistema y experiencias históricas en laboratorios desechables de Minecraft real. El [estado de capacidades](docs/FEATURE_STATUS.md) aclara qué demuestra cada prueba y qué queda pendiente. La [versión pública v1.1.0](https://github.com/iagorobo24-hub/GuiaIA/releases/tag/v1.1.0) es código fuente, no una certificación independiente de producción.

## Rutas para desarrolladores

- **Probar las herramientas de solo lectura:** [Primeros pasos](docs/GETTING_STARTED.md) · [Configuración MCP](docs/MCP_USAGE.md)
- **Conocer el companion:** [Historial QA Node](companion/README.md) · [Manual V1.1](docs/V1_1_USER_MANUAL.md) (referencia de laboratorio)
- **Entender la implementación:** [Arquitectura](docs/ARCHITECTURE.md) · [Informes de capacidades](docs/VERIFIED_CAPABILITIES.md) · [Evolución](docs/PROJECT_EVOLUTION.md)
- **Contribuir o revisar:** [Contribuciones](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Hoja de ruta](docs/ROADMAP.md) · [Auditoría histórica](audit_report.md)

### Ejecutar pruebas sin abrir Minecraft

```sh
python -m venv .venv
# POSIX: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install .
python -m unittest discover -s tests -v
```

Para Node, utiliza la versión 22 o superior e instala las dependencias fijadas de forma local (la primera instalación puede requerir conexión):

```sh
cd companion
npm ci --ignore-scripts --no-audit --no-fund
npm test
```

Los ejecutores QA de Minecraft real son una vía independiente y voluntaria. Necesitan un entorno desechable autorizado, Java/mods compatibles y revisar las licencias y requisitos del juego y los mods. Nunca se deben lanzar contra mundos personales, compartidos o de producción. Consulta [primeros pasos](docs/GETTING_STARTED.md) para distinguir ambas rutas.

## Licencia

El código del proyecto se publica bajo [MIT](LICENSE). Minecraft y Cobblemon son proyectos independientes; sus licencias y requisitos no se sustituyen por la licencia de este repositorio. GuiaIA no está afiliado con Mojang ni Microsoft.
