import socket, asyncio, ipaddress

from netgeo.core.exceptions import InvalidTargetError, SecurityScopeError



async def resolve_domain(domain:str, timeout:float = 5.0) -> list[str]:
    clean_domain = domain.lower().strip()

    try:
        loop = asyncio.get_running_loop()

    except:
        pass
