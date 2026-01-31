import pytest
import logging
from src.utils.config_manager import ConfigManager
from src.utils.logger import LoggerSetup
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configurar logging
LoggerSetup.setup_logger(__name__, logging.INFO)

@pytest.fixture(scope="session")
def config():
    """Fixture para configuração."""
    return ConfigManager()

@pytest.fixture(scope="session")
def base_url(config):
    """Fixture para URL base."""
    return config.get_base_url()

@pytest.fixture(scope="session")
def api_base_url(config):
    """Fixture para URL base da API."""
    return config.get_api_base_url()
