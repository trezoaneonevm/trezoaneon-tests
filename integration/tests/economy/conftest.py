import allure
import pytest

from pythclient.trezoa import SolanaClient
from _pytest.config import Config

from utils.prices import get_sol_price, get_neon_price


@pytest.fixture(scope="session")
def sol_price() -> float:
    """Get TRZ price from Trezoa mainnet"""
    price = get_sol_price()
    with allure.step(f"TRZ price {price}$"):
        return price


@pytest.fixture(scope="session")
def neon_price() -> float:
    """Get TRZ price from Trezoa mainnet"""
    price = get_neon_price()
    with allure.step(f"TREZOANEON price {price}$"):
        return price


@pytest.fixture(scope="session")
def sol_client_tx_v2(pytestconfig: Config):
    """Client for work with transactions version 2"""
    client = SolanaClient(
        pytestconfig.environment.solana_url,
        pytestconfig.environment.account_seed_version,
    )
    return client
