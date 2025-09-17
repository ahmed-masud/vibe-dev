import os
from typing import List

class Settings:
    # Server Configuration
    WEB_HOST: str = os.getenv("WEB_HOST", "127.0.0.1")
    WEB_PORT: int = int(os.getenv("WEB_PORT", "9010"))
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    
    # Security Configuration
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production-please")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    ALGORITHM: str = "HS256"
    
    # Database Configuration
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./vibe_dev.db")
    
    # CORS Configuration - Dynamic based on host and common dev ports
    @property
    def CORS_ORIGINS(self) -> List[str]:
        base_origins = [
            # Frontend development ports (9000-9010 range)
            f"http://localhost:9000",
            f"http://127.0.0.1:9000",
            f"http://localhost:9001", 
            f"http://127.0.0.1:9001",
            f"http://localhost:9002",
            f"http://127.0.0.1:9002",
            # Backend access ports
            f"http://localhost:{self.WEB_PORT}",
            f"http://127.0.0.1:{self.WEB_PORT}",
        ]
        
        # Add network interface origins if not localhost
        if self.WEB_HOST not in ["127.0.0.1", "localhost"]:
            network_origins = [
                f"http://{self.WEB_HOST}:9000",
                f"http://{self.WEB_HOST}:9001", 
                f"http://{self.WEB_HOST}:9002",
                f"http://{self.WEB_HOST}:{self.WEB_PORT}",
            ]
            base_origins.extend(network_origins)
        
        # Add common network ranges for development
        common_ips = ["192.168.1.161", "192.168.1.100", "192.168.1.200", "0.0.0.0"]
        for ip in common_ips:
            if ip != self.WEB_HOST:  # Avoid duplicates
                base_origins.extend([
                    f"http://{ip}:9000",
                    f"http://{ip}:9001",
                    f"http://{ip}:{self.WEB_PORT}",
                ])
        
        return base_origins

settings = Settings()
