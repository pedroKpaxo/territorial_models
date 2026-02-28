from typing import Optional

from .base import BaseGeometricModel, TimeStampedModel
from pydantic import AliasChoices, Field

from .state_city_tags import BrazilianCityTag


class BrazilianState(TimeStampedModel):
    """
    A model that represents a brazilian state, without the geometry.
    """

    code: str = Field(alias=AliasChoices("code", "CD_UF"), description="State code")
    name: str = Field(alias=AliasChoices("name", "NM_UF"), description="State name")
    sigla: str = Field(
        alias=AliasChoices("sigla", "SIGLA"), description="State abbreviation"
    )
    region: str = Field(
        alias=AliasChoices("region", "NM_REGIAO"), description="Region name"
    )
    short_description: Optional[str] = Field(None, description="Short description")
    google_place_id: Optional[str] = Field(None, description="Short description")
    major_cities: Optional[list[BrazilianCityTag]] = Field(
        None, description="Major Cities"
    )
    capital: Optional[BrazilianCityTag] = Field(
        None, description="Capital of the state"
    )
    population: Optional[int] = Field(False, description="Population of the city")

    flag_url: Optional[str] = None


class BrazilianStateGeometry(BaseGeometricModel, BrazilianState):
    """
    A model for the brazilian state + Geometry.
    """

    pass


STATE_FLAGS_MAPPER = {
    "Acre": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/ac.png",
    "Alagoas": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/al.png",
    "Amapá": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/ap.png",
    "Amazonas": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/am.png",
    "Bahia": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/ba.png",
    "Ceará": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/ce.png",
    "Distrito Federal": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/df.png",
    "Espírito Santo": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/es.png",
    "Goiás": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/go.png",
    "Maranhão": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/ma.png",
    "Mato Grosso": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/mt.png",
    "Mato Grosso do Sul": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/ms.png",
    "Minas Gerais": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/mg.png",
    "Paraná": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/pr.png",
    "Paraíba": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/pb.png",
    "Pará": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/pa.png",
    "Pernambuco": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/pe.png",
    "Piauí": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/pi.png",
    "Rio Grande do Norte": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/rn.png",
    "Rio Grande do Sul": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/rs.png",
    "Rio de Janeiro": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/rj.png",
    "Rondônia": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/ro.png",
    "Roraima": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/rr.png",
    "Santa Catarina": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/sc.png",
    "Sergipe": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/se.png",
    "São Paulo": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/sp.png",
    "Tocantins": "https://atlasescolar.ibge.gov.br/images/bandeiras/ufs/to.png",
}
