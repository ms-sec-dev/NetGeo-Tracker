from typing import Any, Optional


class NetGeoError(Exception):
    __slots__ = ("context",)
    
    def __init__(self, message: str, context: Optional[dict[str, Any]] = None):
        super().__init__(message)  
        self.context = context or {}

    @property
    def message(self) -> str:
       
        return self.args[0] if self.args else ""

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(message={self.message!r}, context={self.context!r})"


class ValidationError(NetGeoError):
    pass

class InvalidTargetError(ValidationError):
    pass

class SecurityScopeError(NetGeoError):
    pass
