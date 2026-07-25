from dataclasses import dataclass
from typing import Optional


SPAN_PRIMARY = "Primary"
SPAN_ALL = "All"
VALID_SPANS = (SPAN_PRIMARY, SPAN_ALL)


@dataclass
class Connection:
    """Represents a VNC server connection."""
    name: str
    host: str
    port: int = 5900
    username: Optional[str] = None
    span: str = SPAN_PRIMARY
    
    def __post_init__(self):
        """Validate connection data after initialization."""
        if not self.name.strip():
            raise ValueError("Connection name cannot be empty")
        if not self.host.strip():
            raise ValueError("Host cannot be empty")
        if not (1 <= self.port <= 65535):
            raise ValueError("Port must be between 1 and 65535")
        if self.span not in VALID_SPANS:
            raise ValueError(f"Span must be one of: {', '.join(VALID_SPANS)}")
    
    def to_dict(self) -> dict:
        """Convert connection to dictionary for storage."""
        return {
            'name': self.name,
            'host': self.host,
            'port': self.port,
            'username': self.username,
            'span': self.span
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Connection':
        """Create connection from dictionary."""
        span = data.get('span', SPAN_PRIMARY)
        if span not in VALID_SPANS:
            span = SPAN_PRIMARY
        return cls(
            name=data['name'],
            host=data['host'],
            port=data.get('port', 5900),
            username=data.get('username'),
            span=span
        )
    
    def get_connection_string(self) -> str:
        """Get the connection string for TurboVNC."""
        return f"{self.host}:{self.port}"
    
    def __str__(self) -> str:
        """String representation for display."""
        if self.username:
            return f"{self.name} ({self.username}@{self.host}:{self.port})"
        else:
            return f"{self.name} ({self.host}:{self.port})"
