from territorial_models.schemas.city import (
    BrazilianCity,
    BrazilianCityGeometry,
    BrazilianCityResponse,
)
from territorial_models.schemas.state_city_tags import BrazilianStateTag
from territorial_models.schemas.states import (
    STATE_FLAGS_MAPPER,
    BrazilianState,
    BrazilianStateGeometry,
)

STATE_TAG = {"sigla": "SP", "name": "São Paulo", "code": "35", "region": "Sudeste"}


def test_brazilian_state_accepts_plain_field_names():
    state = BrazilianState(code="35", name="São Paulo", sigla="SP", region="Sudeste")
    assert state.code == "35"
    assert state.sigla == "SP"


def test_brazilian_state_accepts_shapefile_style_aliases():
    state = BrazilianState(CD_UF="35", NM_UF="São Paulo", SIGLA="SP", NM_REGIAO="Sudeste")
    assert state.code == "35"
    assert state.name == "São Paulo"
    assert state.region == "Sudeste"


def test_brazilian_state_geometry_requires_geometry_field():
    state = BrazilianStateGeometry(
        code="35",
        name="São Paulo",
        sigla="SP",
        region="Sudeste",
        geometry={"type": "Point", "coordinates": [0, 0]},
    )
    assert state.geometry == {"type": "Point", "coordinates": [0, 0]}


def test_state_flags_mapper_has_entry_per_known_state_name():
    assert STATE_FLAGS_MAPPER["São Paulo"].endswith("sp.png")
    assert len(STATE_FLAGS_MAPPER) == 27  # 26 states + Distrito Federal


def test_brazilian_city_accepts_plain_and_aliased_fields():
    city = BrazilianCity(code="3550308", name="São Paulo", state=BrazilianStateTag(**STATE_TAG))
    assert city.code == "3550308"

    city_from_shapefile = BrazilianCity(
        CD_MUNICIPIO="3550308", NM_MUNICIPIO="São Paulo", state=BrazilianStateTag(**STATE_TAG)
    )
    assert city_from_shapefile.name == "São Paulo"


def test_brazilian_city_geometry_combines_geometry_and_city_fields():
    city = BrazilianCityGeometry(
        code="3550308",
        name="São Paulo",
        state=BrazilianStateTag(**STATE_TAG),
        geometry={"type": "Point", "coordinates": [0, 0]},
    )
    assert city.geometry["type"] == "Point"
    assert city.code == "3550308"


def test_brazilian_city_response_geometry_is_optional():
    city = BrazilianCityResponse(
        code="3550308", name="São Paulo", state=BrazilianStateTag(**STATE_TAG)
    )
    assert city.geometry is None
