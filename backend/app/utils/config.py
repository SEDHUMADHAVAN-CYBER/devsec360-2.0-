from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "HPI Docking Platform API"
    api_prefix: str = "/api/v1"
    database_url: str = "postgresql+psycopg2://postgres:postgres@db:5432/hpidb"
    upload_dir: str = "./data/uploads"
    docking_output_dir: str = "./data/results"
    receptor_pdbqt_path: str = "./data/receptors/spike.pdbqt"
    vina_executable: str = "vina"
    max_upload_size_mb: int = 20

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
