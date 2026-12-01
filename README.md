# sc_ciud_comu_citprev - Scripts de Cita Previa para Extremadura

## Descripción
Este repositorio contiene scripts automatizados para la gestión de citas previas en la comunidad autónoma de **Extremadura**, cubriendo todos los departamentos, ciudades y ayuntamientos de la región.

### Nombre de la convención
- `ciud` = Ciudad (Badajoz, Cáceres, Mérida, etc.)
- `comu` = Comunidad autónoma (Extremadura)
- `citprev` = Cita previa

## Estructura del repositorio
```
sc_ciud_comu_citprev/
├── scripts/              # Scripts Python y automatización
│   ├── extremadura_citprev.py    # Script principal para SEXPE
│   └── ...
├── src/                  # Código fuente y módulos
│   └── ...
├── dotnet/               # Aplicación .NET para Windows
│   └── MirrorNet/          # Aplicación .NET para mirroring
│       ├── MirrorNet.csproj
│       ├── Program.cs
│       └── mirror.json
├── docs/                 # Documentación
│   └── ...
├── tests/                # Pruebas y validación
│   └── ...
└── README.md             # Este archivo
## Scripts Disponibles

### extremadura_citprev.py
Script principal para consultar y gestionar citas previas en Extremadura.

**Comandos disponibles:**
- `python3 extremadura_citprev.py --all` - Consultar disponibilidad en todas las ciudades
- `python3 extremadura_citprev.py --ciudad Badajoz` - Consultar para una ciudad específica
- `python3 extremadura_citprev.py --departamentos` - Listar departamentos de la Junta
- `python3 extremadura_citprev.py --municipios` - Listar todos los municipios
- `python3 extremadura_citprev.py --help` - Mostrar ayuda

### Características
- ✅ Todas las ciudades de Extremadura: Badajoz, Cáceres, Mérida, y demás localidades
- ✅ Todos los departamentos: Empleo, Formación, Seguridad Social, Desarrollo Económico
- ✅ Consulta de ayuntamientos y municipios
- ✅ Detección de disponibilidad de citas
- ✅ Informes de estado en Markdown
- ✅ Compatible con Linux y Windows

## Sistema SEXPE
Los scripts están diseñados para interactuar con el sistema **SEXPE** (Servicio Extremeño de Empleo):
- URL base: https://sexpeemplea.juntaex.es
- Portal de cita previa: https://sexpeemplea.juntaex.es/inicio_cita_previa

## Configuración
Para personalizar el script para ciudades específicas, edite el diccionario `EXTREMIURDA_CITIES` en el archivo `scripts/extremadura_citprev.py` añadiendo o modificando:
- `url_suffix`: Sufijo de URL para la ciudad
- `departments`: Departamentos relevantes para esa ciudad
- `ayuntamientos`: Lista de municipios/ayuntamientos