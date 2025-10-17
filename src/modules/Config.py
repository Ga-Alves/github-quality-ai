import os
import sys
from pathlib import Path
from dotenv import load_dotenv


class Config:
    
    def __init__(self):
        self.mode = self._detect_mode()
        self._load_environment_variables()
        self._set_attributes()
        
    def _detect_mode(self) -> str:
        env_path = Path('.') / '.env'
        return "development" if env_path.exists() else "production"
    
    def _load_environment_variables(self) -> None:
        if self.mode == "development":
            env_path = Path('.') / '.env'
            if env_path.exists():
                load_dotenv(dotenv_path=env_path)
                print("✅ Variáveis de ambiente carregadas do arquivo .env")
            else:
                print("⚠️  Modo development mas arquivo .env não encontrado")
        else:
            print("🔧 Modo production - usando variáveis de ambiente do sistema")
    
    def _set_attributes(self) -> None:
        self.github_token = os.getenv('GITHUB_TOKEN')
        self.github_owner = os.getenv('GITHUB_OWNER')
        self.github_repo = os.getenv('GITHUB_REPO')
        self.github_pr = os.getenv('GITHUB_PR')

    def get_env_var(self):
        return {
        "gh_token": self.github_token,
        "gh_owner": self.github_owner,
        "gh_repo": self.github_repo,
        "gh_pr": self.github_pr,
        }
    
    
    def validate(self) -> bool:
        required_vars = {
            'GITHUB_TOKEN': self.github_token,
        }
        
        missing_vars = [
            var_name for var_name, var_value in required_vars.items() 
            if not var_value
        ]
        
        if missing_vars:
            error_msg = (
                f"❌ Variáveis de ambiente obrigatórias não configuradas: {', '.join(missing_vars)}\n"
                f"💡 Configure no arquivo .env ou variáveis de ambiente do sistema:\n"
            )
  
            raise ValueError(error_msg)
        
        print("✅ Todas as variáveis de ambiente validadas com sucesso!")
        return True

if __name__ == "__main__":
    config = Config()
    print("🔍 Teste de configurações:")
    print(f"Modo: {config.mode}")
    
    try:
        config.validate()
        print("✅ Configurações válidas!")
    except ValueError as e:
        print("❌ Configurações inválidas:")
        print(e)
        sys.exit(1)