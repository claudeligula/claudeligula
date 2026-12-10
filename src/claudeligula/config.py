from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    ANTHROPIC_API_KEY: str | None = None
    CALYPSO_MODEL: str = "claude-sonnet-4-20250514"

    X_BEARER_TOKEN: str | None = None
    X_API_KEY: str | None = None
    X_API_SECRET: str | None = None
    X_ACCESS_TOKEN: str | None = None
    X_ACCESS_SECRET: str | None = None
    X_HANDLE: str = "claudeligula"

    CALYPSO_SOLANA_ADDRESS: str = "5XUTh7TocCeeexkyGSo4dwf22NRVhT57V7UJHWde5xRR"
    CALYPSO_BTC_ADDRESS: str = "bc1qqus698s6z6e5ac4sffcj4236a2svt2gky7zm5t"
    CALYPSO_EVM_ADDRESS: str = "0x488B9580f12af555bAFFA9E80a3d998fCe2Ca17D"
    SOLANA_RPC_URL: str = "https://api.mainnet-beta.solana.com"
    EVM_RPC_URL: str = "https://eth.llamarpc.com"

    COMPUTE_BUDGET_USD: float = 50.0
    COMPUTE_PROVIDER: str = "anthropic"
    ACI_TARGET: str = "aci"


def load_settings() -> Settings:
    return Settings()
