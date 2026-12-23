import ipaddress
import re
from netgeo.core.exceptions import InvalidTargetError, SecurityScopeError


DOMAIN_REGEX = re.compile(
    r"^(?!-)[A-Za-z0-9-]{1,63}(?<!-)(\.[A-Za-z0-9-]{1,63}(?<!-))*\.[A-Za-z]{2,}$"
)


def validate_target(target: str) -> str:
    
    if not target or not isinstance(target, str):
        raise InvalidTargetError(
            "Target cannot be empty and must be a string.",
            context={"target": target},
        )

    clean_target = target.strip()

    
    if clean_target.lower() == "localhost" or clean_target.lower().endswith(".localhost"):
        raise SecurityScopeError(
            f"Target domain '{clean_target}' points to local scope.",
            context={"target": clean_target, "threat": "LOCALHOST_FORBIDDEN"},
        )

    
    try:
        ip_obj = ipaddress.ip_address(clean_target)

     
        if ip_obj.is_loopback or ip_obj.is_private or ip_obj.is_reserved or ip_obj.is_link_local:
            raise SecurityScopeError(
                f"Target IP '{clean_target}' is inside a restricted network scope.",
                context={"target": clean_target, "scope": "private_or_loopback"},
            )

        return str(ip_obj)

    except ValueError:
        
        pass

    
    if len(clean_target) > 253:
        raise InvalidTargetError(
            f"Domain name exceeds maximum allowed length of 253 characters.",
            context={"target": clean_target, "length": len(clean_target)},
        )

    
    if not DOMAIN_REGEX.match(clean_target):
        raise InvalidTargetError(
            f"Target '{clean_target}' is neither a valid public IP nor a valid domain name.",
            context={"target": clean_target}
        )

    return clean_target.lower()

