from claudeligula.config import Settings
from claudeligula.wallet import Wallets


def test_addresses():
    w = Wallets(Settings())
    assert w.settings.CALYPSO_SOLANA_ADDRESS.startswith("5XUT")
    assert w.settings.CALYPSO_BTC_ADDRESS.startswith("bc1q")
    assert w.settings.CALYPSO_EVM_ADDRESS.startswith("0x488")
