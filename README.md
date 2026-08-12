# territorial_models

[![CI](https://github.com/pedroKpaxo/territorial_models/actions/workflows/ci.yml/badge.svg)](https://github.com/pedroKpaxo/territorial_models/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](pyproject.toml)

Shared [Pydantic](https://docs.pydantic.dev/) schemas and [GeoPandas](https://geopandas.org/) helpers for
working with Brazilian territorial and geographic data: states, cities, regions, businesses, tourism,
roads, users, and more. Built with MongoDB-friendly models in mind (`ObjectId` support, GeoJSON points,
projection/aggregation helpers).

## Installation

Install directly from GitHub with `pip`:

```bash
pip install "territorial_models @ git+https://github.com/pedroKpaxo/territorial_models.git"
```

Or with `uv`:

```bash
uv add "territorial_models @ git+https://github.com/pedroKpaxo/territorial_models.git"
```

Pin to a tag/release for reproducible installs, e.g. `@v0.1.0` appended to the URL above.

## What's inside

- **`territorial_models.schemas`** — Pydantic models for:
  - `states`, `city`, `region`, `state_city_tags` — Brazilian states, cities, and regions (with optional geometry)
  - `business` — generic business/company profile schema
  - `user`, `abstract_user` — base user and profile models
  - `articles` — news article and article-event models
  - `event` — event/venue models
  - `tourism` — touristic circuit models
  - `roads` — highway/road models
  - `google_places` — schemas for ingesting Google Places API data
  - `links_and_socials` — links, social profiles, and RSS feed models
  - `base` — shared abstractions: `HasId` (Mongo `ObjectId` handling), `TimeStampedModel`, `GeoPoint`, `BaseGeometricModel`
- **`territorial_models.dataframe_helpers`** — convert `GeoDataFrame`/`GeoSeries` rows into `BrazilianCityGeometry` / `BrazilianStateGeometry` models
- **`territorial_models.utils`** — small utilities: `slugify`, `utc_now`, `get_projection_from_model`, `mongo_read_shape_stages` (MongoDB aggregation helpers for Pydantic models)

## Usage

### Working with schemas

```python
from territorial_models.schemas.states import BrazilianState

state = BrazilianState(code="35", name="São Paulo", sigla="SP", region="Sudeste")
print(state.model_dump())
```

### Building models from a GeoDataFrame

```python
import geopandas as gpd
from territorial_models.dataframe_helpers import create_states_from_dataframe

gdf = gpd.read_file("states.geojson")
states = create_states_from_dataframe(gdf)
```

### MongoDB projection helpers

```python
from territorial_models.schemas.states import BrazilianState
from territorial_models.utils import mongo_read_shape_stages

pipeline = mongo_read_shape_stages(BrazilianState)
# use `pipeline` in a MongoDB aggregation to shape documents into BrazilianState's fields
```

## Development

This project uses [`uv`](https://docs.astral.sh/uv/) for dependency management.

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
```

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

Distributed under the [MIT License](LICENSE).
