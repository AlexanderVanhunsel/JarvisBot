# EISEN
# 1) leest .env in als één object -> os.getenv over hele code is vervelend
# 2) Fast Fail: als er een gegeven mist -> crash bij opstart
# 3) Object moet @immutable zijn
"""Centrale configuratie van Jarvis, ingelezen uit backend/.env."""

from functools import lru_cache
from pathlib import Path

from pydantic import Field, SecretStr, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parent / ".env"

#BaseSettings is super klasse
class Settings(BaseSettings):
    # model_config:       zelf is van de superklasse. subklasse schrijft het attribuut over
    # SettingsConfigDict: import van pydantic_settings
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=False,   # LLM_MODEL in .env -> llm_model hier
        extra="ignore",         # onbekende variabelen in .env negeren
        frozen=True,            # immutable
    )

    # --- LLM-provider -----------------------------------------------------
    llm_base_url: str
    llm_api_key: SecretStr      # toont '**********' in print/logs/fouten
    llm_model: str

    # --- Gedrag van de client ----------------------------------------------
    #Field(default, greater than) voor extra regels op te leggen aan een veld. ge = greater or equal / le = less or equal
    llm_timeout: float = Field(default=60.0, gt=0)
    llm_max_retries: int = Field(default=1, ge=0, le=5)

    # --- Server : beveiliging v/d browser: later "*" -> domeinnaam zodat andere websites Jarvis niet kunnen bereiken met requests-----
    #["*"] = lijst met één element
    cors_origins: list[str] = ["*"]


@lru_cache #zo'n @'s = decorator: extra gedrag toevoegen aan een functie / cache: dus eerst aanroep maakt Settings() aan, volgende opgeslagen in de cache.
def get_settings() -> Settings:
    return Settings()


# Fail fast: valideer bij het importeren, dus bij het opstarten van de server.
try:
    settings = get_settings()
except ValidationError as error:
    missing = ", ".join(str(e["loc"][0]).upper() for e in error.errors())
    raise SystemExit(
        f"Configuratiefout in {ENV_FILE}: controleer {missing}"
    ) from None